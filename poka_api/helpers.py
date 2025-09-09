"""Helpful poka actions"""
import math
import logging

_LOGGER = logging.getLogger()
_LOGGER.addHandler(logging.StreamHandler())
_LOGGER.setLevel(logging.DEBUG)


class PokaHelpers:
    def __init__(self, api):
        self.api = api

    async def async_endorse_users(
        self,
        user_ids=[],
        skill_ids=[],
        endorsement_date=None,
        level=None,
        note=None,
        pictures=[],
        videos=[],
        documents=[],
    ):
        endorsed_users = {}
        failed_users = {}

        for skill_id in skill_ids:
            endorsed_users[skill_id] = []
            failed_users[skill_id] = []
            for user_id in user_ids:
                try:
                    await self.api.async_endorse_skill(
                        user_id=user_id,
                        skill_id=skill_id,
                        endorsement_date=endorsement_date,
                        level=level,
                        note=note,
                        pictures=pictures,
                        videos=videos,
                        documents=documents,
                    )
                    endorsed_users[skill_id].append(user_id)
                except Exception as e:
                    failed_users[skill_id].append(f"User: {user_id}, Error: {e}")
        return {"endorsed_users": endorsed_users, "failed_users": failed_users}

    async def async_get_team(self, user_id=None):
        offset = 20
        member_ids = []

        res = await self.api.async_get_lms_team_members(supervisor_id=user_id)
        for block in range(math.ceil(res["count"] / offset)):
            res = await self.api.async_get_lms_team_members(
                supervisor_id=user_id,
                fields={"offset": block * offset, "limit": offset},
            )
            for user in res["results"]:
                member_ids.append(user["id"])
        return member_ids

    async def aysnc_clone_team(
        self, source_user_id=None, destination_user_id=None, include_source_user=True
    ):
        """Clone the team of one user to another"""
        if not source_user_id and destination_user_id:
            return "Source and Destination user ids are required."

        member_ids = await self.async_get_team(user_id=source_user_id)

        if include_source_user:
            member_ids.append(source_user_id)

        if member_ids:
            await self.api.async_update_lms_teams(
                team_id=destination_user_id, members=member_ids
            )

        return f"Cloned {len(member_ids)} from user {source_user_id} to user {destination_user_id}"

    async def approve_all_work_instructions(self):
        """Approve all work instructions the user has the authority to approve"""
        wi_ids = []

        next_link = True
        offset = 0
        while next_link:
            _LOGGER.debug("Getting next %s ids, retrieved %s ids" % (50, offset))
            res = await self.api.async_get_wi_require_approval(
                fields={
                    "limit": 50,
                    "offset": offset,
                    "content_type": "workinstructiontranslation",
                    "fields": "id",
                    "required_user_action": "true",
                }
            )
            wi_ids += res["results"]
            if not res["next"]:
                next_link = False
            offset += len(res["results"])

        for wi in wi_ids:
            res = await self.api.async_get_wi_require_approval(
                approbration_id=wi["id"], fields={"fields": "conditions__id"}
            )
            for apid in res["conditions"]:
                _LOGGER.debug(f"Approving {apid['id']}")
                await self.api.async_approve_work_instruction(
                    condition_id=apid["id"], note="API Approval"
                )

        return f"Approved {len(wi_ids)}"

    async def async_endorsements_by_age(self, plants=None):
        """List all open endorsement requests with the date they were requested
       /api/v2.2/lms/members/?status=request_sent&fields=user__id,skills_state__id"""

        results = []
        user_skills = {}

        next_link = True
        offset = 0
        while next_link:
            _LOGGER.debug("Getting next %s ids, retrieved %s ids" % (50, offset))
            res = await self.api.async_get_lms_members(
                fields={
                    "limit": 50,
                    "offset": offset,
                    "fields": "user__id,user__first_name,user__last_name,skills_state__id,skills_state__skill__name,skills_state__pending_request",
                    "plants": plants,
                    "status": "request_sent",
                }
            )
            results += res["results"]
            if not res["next"]:
                next_link = False
            offset += len(res["results"])

        for res in results:
            user_skills[res["user"]["id"]] = {
                "results": {},
                "user_id": res["user"]["id"],
                "first_name": res["user"]["first_name"],
                "last_name": res["user"]["last_name"],
            }

            for skill in res["skills_state"]:
                if skill["pending_request"]:
                    skill_res = await self.api.async_get_lms_skill_history(
                        fields={"limit": 1},
                        skill_id=skill["id"],
                        member_id=res["user"]["id"],
                    )
                    if skill_res["results"]:
                        user_skills[res["user"]["id"]]["results"][skill["id"]] = {
                            "type": skill_res["results"][0]["object_type"],
                            "created": skill_res["results"][0]["created"],
                            "skill_name": skill["skill"]["name"]["en"],
                        }
        _LOGGER.info("Found %s users with endorsement requests." % (len(user_skills)))
        return {"count": len(user_skills), "results": user_skills}

    async def async_work_instructions_without_skills(self, plants=None):
        """List all work instructions that are not part of a skill
        /api/v2.2/lms/skills/?fields=id,steps__contents"""

        skill_ids = []
        wi_used_in_skills = []
        wi_ids = []
        wi_info = {}
        wi_not_in_skills_info = {}

        next_link = True
        offset = 0
        while next_link:
            _LOGGER.debug("Getting next %s ids, retrieved %s ids" % (50, offset))
            res = await self.api.async_get_lms_skills(
                fields={
                    "limit": 50,
                    "offset": offset,
                    "fields": "id,steps__contents,name",
                    "plants": plants,
                }
            )
            skill_ids += res["results"]
            if not res["next"]:
                next_link = False
            offset += len(res["results"])

        for skill in skill_ids:
            for step in skill["steps"]:
                for content in step["contents"]:
                    if content["object_type"] == "workinstruction":
                        wi_used_in_skills.append(content["data"]["id"])

        next_link = True
        offset = 0
        while next_link:
            _LOGGER.debug("Getting next %s ids, retrieved %s ids" % (50, offset))
            res = await self.api.async_get_work_instructions(
                fields={
                    "limit": 50,
                    "offset": offset,
                    "fields": "id,translations",
                    "plants": plants,
                    "status": "approved",
                }
            )
            for wi in res["results"]:
                wi_ids.append(wi["id"])
                wi_info[wi["id"]] = {
                    "id": wi["id"],
                    "title": wi["translations"]["en"]["title"],
                    "link": f"https://wrk.poka.io/app/#/work-instructions/guides/{wi['id']}/en",
                }
            if not res["next"]:
                next_link = False
            offset += len(res["results"])

        wi_not_in_skills = list(set(wi_ids).difference(wi_used_in_skills))

        for wi_id in wi_not_in_skills:
            wi_not_in_skills_info[wi_id] = wi_info[wi_id]

        _LOGGER.info(
            "Found %s skills, with %s WIs, There are %s WIs without associated skills."
            % (len(skill_ids), len(wi_used_in_skills), len(wi_not_in_skills))
        )
        return {"count": len(wi_not_in_skills), "results": wi_not_in_skills_info}
