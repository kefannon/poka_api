from .auth import Auth
from urllib.parse import urlencode, urljoin
from aiohttp import FormData


class PokaApi:
    def __init__(self, auth: Auth):
        """Initialize the API and store the auth so we can make requests."""
        self.auth = auth

    async def get_from_api(self, endpoint, params):
        resp = await self.auth.request("get", endpoint, params=params)
        try:
            resp.raise_for_status()
            res = await resp.json()
        except:
            print(resp.headers)
            raise
        res['X-RateLimit-Limit'] = resp.headers['X-RateLimit-Limit']
        res['X-RateLimit-Remaining'] = resp.headers['X-RateLimit-Remaining']
        return res

    async def async_get_rate_limit(self):
        """Get the current rate-limit"""
        resp = await self.auth.request("get", f"rate-limit")
        resp.raise_for_status()
        return await resp.json()

    async def async_get_products(self, product_id="", fields={}):
        """Get a product or products"""
        resp = await self.auth.request("get", f"products/{product_id}", params=fields)
        resp.raise_for_status()
        return await resp.json()

    async def async_add_product(
        self,
        pictures=[],
        production_plants=[],
        description=None,
        references=[],
        related_products=[],
        barcodes=None,
        documents=[],
        category=None,
        number=None,
    ):
        """Add a product"""
        data = {
            "documents": documents,
            "barcodes": barcodes,
            "production_plants": production_plants,
            "references": references,
            "pictures": pictures,
            "description": description,
            "related_products": related_products,
            "category": category,
            "number": number,
        }
        resp = await self.auth.request("post", "products/", json=data)
        resp.raise_for_status()
        return await resp.json()

    async def async_get_product_categories(self, category_id="", fields={}):
        """Get a product category or categories"""
        resp = await self.auth.request(
            "get", f"product-categories/{category_id}", params=fields
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_get_workstation(self, workstation_id="", fields={}):
        """Get a product workstation or workstations"""
        resp = await self.auth.request("get", f"cells/{workstation_id}", params=fields)
        resp.raise_for_status()
        return await resp.json()

    async def async_add_workstation(
        self,
        isStored=True,
        picture=None,
        plant=None,
        primary_name=None,
        production_line=None,
        references=[],
    ):
        """Add a workstation"""
        data = {
            "isStored": isStored,
            "picture": picture,
            "plant": plant,
            "primary_name": primary_name,
            "production_line": production_line,
            "references": references,
        }
        resp = await self.auth.request("post", "cells/", json=data)
        resp.raise_for_status()
        return await resp.json()

    async def async_update_workstation(
        self,
        workstation_id=None,
        picture=None,
        plant=None,
        primary_name=None,
        production_line=None,
        references=[],
        other_names="",
        description="",
    ):
        """Update a workstation"""
        data = {
            "picture": picture,
            "plant": plant,
            "primary_name": primary_name,
            "production_line": production_line,
            "references": references,
            "other_names": other_names,
            "description": description,
        }
        resp = await self.auth.request("patch", f"cells/{workstation_id}/", json=data)
        resp.raise_for_status()
        return await resp.json()

    async def async_add_workstation_image(self, filename=None, file=None):
        """Add a workstation image"""
        if not filename:
            raise ValueError("A file name must be provided.")
        if not file:
            raise ValueError("A bytes object must be provided.")
        files = {"file": (filename, file)}
        resp = await self.auth.request("post", "cell-pictures/", files=files)
        resp.raise_for_status()
        return await resp.json()

    async def async_get_equipment(self, equipment_id="", fields={}):
        """Get equipment"""
        resp = await self.auth.request(
            "get", f"equipments/{equipment_id}", params=fields
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_list_equipment_products(self, equipment_id="", fields={}):
        """Get equipment products"""
        resp = await self.auth.request(
            "get", f"equipments/{equipment_id}/products/", params=fields
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_get_news_types(self, type_id="", fields={}):
        """Get news type or types"""
        resp = await self.auth.request("get", f"news-types/{type_id}", params=fields)
        resp.raise_for_status()
        return await resp.json()

    async def async_delete_news(self, news_id="", fields={}):
        """delete news"""
        resp = await self.auth.request("delete", f"news/{news_id}", params=fields)
        resp.raise_for_status()
        return resp

    async def async_get_news(self, news_id="", fields={}):
        """Get news"""
        resp = await self.auth.request("get", f"news/{news_id}", params=fields)
        resp.raise_for_status()
        return await resp.json()

    async def async_list_news(self, fields={}):
        """List news"""
        resp = await self.auth.request("get", "factory-feed", params=fields)
        resp.raise_for_status()
        return await resp.json()

    async def async_add_news(
        self,
        content=None,
        news_type=None,
        allow_comments=True,
        plants=[],
        departments=[],
        production_lines=[],
        tags=[],
        divisions=[],
        pictures=[],
        published_at=None,
        references=[],
        video=None,
    ):
        """Post News"""
        data = {
            "content": content,
            "news_type": news_type,
            "allow_comments": allow_comments,
            "plants": plants,
            "departments": departments,
            "production_lines": production_lines,
            "tags": tags,
            "divisions": divisions,
            "pictures": pictures,
            "published_at": published_at,
            "references": references,
            "video": video,
        }
        data = {k: v for k, v in data.items() if v is not None and v != []}
        resp = await self.auth.request("post", "news/", json=data)
        resp.raise_for_status()
        return await resp.json()

    async def async_modify_news(
        self,
        news_id="",
        content=None,
        news_type=None,
        allow_comments=True,
        plants=[],
        departments=[],
        production_lines=[],
        tags=[],
        divisions=[],
        pictures=[],
        published_at=None,
        references=[],
        video=None,
    ):
        """Post News"""
        data = {
            "content": content,
            "news_type": news_type,
            "allow_comments": allow_comments,
            "plants": plants,
            "departments": departments,
            "production_lines": production_lines,
            "tags": tags,
            "divisions": divisions,
            "pictures": pictures,
            "published_at": published_at,
            "references": references,
            "video": video,
        }
        data = {k: v for k, v in data.items() if v is not None and v != []}
        resp = await self.auth.request("patch", f"news/{news_id}", json=data)
        resp.raise_for_status()
        return await resp.json()

    async def async_get_guide_categories(self, fields={}):
        """Get Guide Categories"""
        resp = await self.auth.request("get", "guide-categories", params=fields)
        resp.raise_for_status()
        return await resp.json()

    async def async_get_troubleshoot_categories(self, fields={}):
        """Get Troubleshoot Categories"""
        resp = await self.auth.request("get", "troubleshoot-categories", params=fields)
        resp.raise_for_status()
        return await resp.json()

    async def async_get_plant(self, plant_id="", fields={}):
        """Get plant or plants"""
        resp = await self.auth.request("get", f"plants/{plant_id}", params=fields)
        resp.raise_for_status()
        return await resp.json()

    async def async_get_production_line(self, line_id="", fields={}):
        """Get prodution line or lines"""
        resp = await self.auth.request(
            "get", f"production-lines/{line_id}", params=fields
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_get_users(self, user_id="", fields={}):
        """Get user or users
        Optional fields:
            username
            count
            statistics
            group
            language
            employee_number
            is_active
            title
            other_names
            modified
            departments
            is_supervisor
            is_guru
            home_plant
            skills_workstations
            shift
            license_type
            skills_plants
            skills_production_lines
            email
            permissions"""
        #resp = await self.auth.request("get", f"users/{user_id}", params=fields)
        #resp.raise_for_status()
        #res = await resp.json()
       # res['X-RateLimit-Limit'] = resp.headers['X-RateLimit-Limit']
       # res['X-RateLimit-Remaining'] = resp.headers['X-RateLimit-Remaining']
        res = await self.get_from_api(f"users/{user_id}", params=fields)
        return res

    async def async_get_departments(self, department_id="", fields={}):
        """Get deparment or departments"""
        resp = await self.auth.request(
            "get", f"departments/{department_id}", params=fields
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_get_shifts(self, shift_id="", fields={}):
        """Get shift or shifts"""
        resp = await self.auth.request("get", f"shifts/{shift_id}", params=fields)
        resp.raise_for_status()
        return await resp.json()

    async def async_get_titles(self, title_id="", fields={}):
        """Get title or titles"""
        resp = await self.auth.request("get", f"titles/{title_id}", params=fields)
        resp.raise_for_status()
        return await resp.json()

    # KPI functions
    async def async_get_user_connections(self, fields={}):
        """Get User Connections
           Fields:
           is_active=true
           start=2018-06-01
           end=2018-08-25
           offset=
           home_plants=7"""
        resp = await self.auth.request("get", "kpi/connected-users", params=fields)
        resp.raise_for_status()
        return await resp.json()

    async def async_get_connected_users(self, fields={}):
        """
        Get Connected Users
        Fields:
        is_active=true
        start=2018-06-01
        end=2018-08-25
        offset=
        home_plants=7
        ordering=last_name,first_name
        """
        resp = await self.auth.request("get", "kpi/cconnections", params=fields)
        resp.raise_for_status()
        return await resp.json()

    async def async_get_news_created(self, fields={}):
        """Get news or problems created
           Fields:
           is_active=true
           start=2018-06-01
           end=2018-08-25
           entry_type=news_entry or problem_entry
           offset=
           plant_related"""
        resp = await self.auth.request("get", "kpi/news-creation", params=fields)
        resp.raise_for_status()
        return await resp.json()

    async def async_get_guides_created(self, fields={}):
        """Get Guides Created
           Fields:
           start=2018-06-01
           end=2018-08-25
           plants="""
        resp = await self.auth.request("get", "kpi/guide-creation", params=fields)
        resp.raise_for_status()
        return await resp.json()

    async def async_get_troubleshoots_created(self, fields={}):
        """Troubleshoots Created
           Fields:
           start=2018-06-01
           end=2018-08-25
            plants="""
        resp = await self.auth.request(
            "get", "kpi/troubleshoot-creation", params=fields
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_get_user_stats(self, fields={}):
        """
        Get User Stats
        Fields:
        is_active=true
        offset=
        home_plants=        
        """
        resp = await self.auth.request("get", "kpi/user-stats", params=fields)
        resp.raise_for_status()
        return await resp.json()

    async def async_get_products_for_prodcat(self, parent_lookup_category=None):
        """GET /api/v2.2/product-categories/{parent_lookup_category}/products/"""
        resp = await self.auth.request(
            "get", f"product-categories/{parent_lookup_category}/products"
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_update_equipment_products(self, equipment_id=None, products=[]):
        """Update products on a equipment"""
        data = {"products": products}
        resp = await self.auth.request(
            "patch", f"equipments/{equipment_id}/", json=data
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_add_product_barcode(
        self, product_id=None, code_type=None, value=None
    ):
        """Add a code to an equipment
           Allowed Types  { Aztec , Code 39 , Code 93 , Code 128 , Data Matrix , EAN-8 , EAN-13 , ITF , PDF417 , QR Code , UPCA , UPCE }
           POST /api/v2.2/products/{parent_lookup_object_id}/barcodes/
           """
        data = {"format": code_type, "text": value}
        resp = await self.auth.request(
            "post", f"products/{product_id}/barcodes/", json=data
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_delete_product_barcode(self, product_id=None, barcode_id=None):
        """Delete a code to an equipment
           products/{parent_lookup_object_id}/barcodes/{id}
           """
        resp = await self.auth.request(
            "delete", f"products/{product_id}/barcodes/{barcode_id}/"
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_set_equipment_parameter(
        self, production_param=None, equipment_id=None, product_id=None, value=None
    ):
        """Set parameter values
        POST /api/v2.2/equipments/{equipment_pk}/products/{product_pk}/parameter-values/
        """
        data = [
            {
                "note": "Auto set",
                "production_parameter": production_param,
                "value": value,
            }
        ]
        resp = await self.auth.request(
            "post",
            f"equipments/{equipment_id}/products/{product_id}/parameter-values/",
            json=data,
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_get_model_production_params(self, equipment_model_id=""):
        """GET /api/v2.2/models/{parent_lookup_equipment_model}/production-parameters/"""
        resp = await self.auth.request(
            "get", f"models/{equipment_model_id}/production-parameters"
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_get_work_instructions(self, wi_id="", fields={}):
        """Get a Work Instruction or Work Instructions"""
        resp = await self.auth.request(
            "get", f"work-instructions/{wi_id}", params=fields
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_add_work_instruction(self, content=None):
        """Add a work instruction"""
        resp = await self.auth.request("post", "work-instructions/", json=content)
        resp.raise_for_status()
        return await resp.json()

    async def async_add_picture(self, file=None, filename=None, caption=None):
        """Add a picture"""
        if not filename:
            raise ValueError("A file name must be provided.")
        if not file:
            raise ValueError("A bytes object must be provided.")
        data = FormData()
        data.add_field("file", file, filename=filename)
        resp = await self.auth.request("post", "pictures/", data=data)
        resp.raise_for_status()
        return await resp.json()

    async def async_get_wi_require_approval(self, approbration_id="", fields={}):
        """Get Work Instructions that require approval or if approbration_id specified get approval conditions
         for that approbation, work_instruction_type can be guide or troubleshoot"""
        resp = await self.auth.request(
            "get", f"approbation-versions/{approbration_id}", params=fields
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_approve_work_instruction(
        self, condition_id="", note=None, status="approved"
    ):
        """Approve a WI"""
        data = {"note": note, "status": status}
        resp = await self.auth.request(
            "patch", f"approbation-conditions/{condition_id}/", json=data
        )
        resp.raise_for_status()
        return await resp.json()

    # LMS
    async def async_get_lms_members(self, member_id="", fields={}):
        """List or retrieve LMS members"""
        resp = await self.auth.request("get", f"lms/members/{member_id}", params=fields)
        resp.raise_for_status()
        return await resp.json()

    async def async_get_lms_skill_history(self, member_id="", skill_id="", fields={}):
        """Retrieve LMS members skill history"""
        resp = await self.auth.request(
            "get",
            f"lms/members/{member_id}/skills-state/{skill_id}/history/",
            params=fields,
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_get_lms_teams(self, team_id="", fields={}):
        """List or retrieve LMS teams"""
        resp = await self.auth.request("get", f"lms/teams/{team_id}", params=fields)
        resp.raise_for_status()
        return await resp.json()

    async def async_update_lms_teams(self, team_id="", members=[]):
        """Update LMS teams"""
        if team_id in members:
            members.remove(team_id)
        resp = await self.auth.request(
            "patch", f"lms/teams/{team_id}/", json={"members": members}
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_get_lms_team_members(self, supervisor_id="", fields={}):
        """List or retrieve LMS teams"""
        resp = await self.auth.request(
            "get", f"lms/teams/{supervisor_id}/members", params=fields
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_get_lms_members_skills(self, user_id="", skill_id="", fields={}):
        """List or retrieve LMS skills available to a user or get a user's skill"""
        resp = await self.auth.request(
            "get",
            f"lms/teams/members/{user_id}/skill[s]-state[s]/{skill_id}",
            params=fields,
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_get_lms_skills(self, skill_id="", fields={}):
        """List or retrieve LMS skills"""
        resp = await self.auth.request("get", f"lms/skills/{skill_id}", params=fields,)
        # resp.raise_for_status()
        # return await resp.json()
        res = await self.get_from_api(f"lms/skills/{skill_id}", params=fields)
        return res

    async def async_get_lms_team_members_with_skils(self, skill_id="", fields={}):
        """List all team member with the given skill"""
        resp = await self.auth.request("get", f"lms/skills/{skill_id}/members/", params=fields,)
        resp.raise_for_status()
        return await resp.json()

    async def async_endorse_skill(
        self,
        user_id="",
        skill_id="",
        endorsement_date=None,
        level=None,
        note=None,
        pictures=[],
        videos=[],
        documents=[],
    ):
        """Endorse a user's skill
        level options are (0, 25, 50, 75, 100)"""
        data = {
            "endorsement_date": endorsement_date,
            "level": level,
            "note": note,
            "pictures": pictures,
            "videos": videos,
            "documents": documents,
        }

        data = {k: v for k, v in data.items() if v is not None and v != []}
        resp = await self.auth.request(
            "post", f"lms/members/{user_id}/skill-state/{skill_id}/endorse/", json=data,
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_get_content_card(self, card_id="", fields={}):
        """List or retrieve content cards"""
        resp = await self.auth.request(
            "get", f"integrations/cards/{card_id}", params=fields
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_create_content_card(
        self,
        content_id="",
        external_id=None,
        ios_url=None,
        label=None,
        name=None,
        picture=None,
        web_url=None,
    ):
        """Create a content card"""
        data = {
            "content_object": content_id,
            "external_id": external_id,
            "label": label,
            "name": name,
            "picture": picture,
            "web_url": web_url,
            "ios_url": ios_url,
        }

        data = {k: v for k, v in data.items() if v is not None and v != []}
        resp = await self.auth.request("post", "integrations/cards/", json=data)
        resp.raise_for_status()
        return await resp.json()

    async def async_delete_content_card(self, card_id=""):
        """Delete a content card"""
        resp = await self.auth.request("delete", f"integrations/cards/{card_id}")
        resp.raise_for_status()
        return await resp.json()

    async def async_update_content_card(
        self,
        content_id=None,
        external_id=None,
        ios_url=None,
        label=None,
        name=None,
        picture=None,
        web_url=None,
        card_id="",
    ):
        """Update a content card"""
        data = {
            "content_object": content_id,
            "external_id": external_id,
            "label": label,
            "name": name,
            "picture": picture,
            "web_url": web_url,
            "ios_url": ios_url,
        }

        data = {k: v for k, v in data.items() if v is not None and v != []}
        resp = await self.auth.request(
            "patch", f"integrations/cards/{card_id}", json=data
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_create_news_assignment(
        self, news_id="", assignees=[], comment="", status="not_completed", fields={}
    ):
        """Create a news assingment
            assignees list of user_ids
            status, 'completed' or 'not_completed'"""

        data = {
            "assignees": assignees,
            "comment": comment,
            "status": status,
        }
        resp = await self.auth.request(
            "post", f"news/{news_id}/assignments/", params=fields, json=data
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_get_user_preferences(self, user_id="", fields={}):
        """List all preferences for a user"""
        resp = await self.auth.request(
            "get", f"users/{user_id}/preferences/", params=fields
        )
        resp.raise_for_status()
        return await resp.json()

    # Form Completions

    async def async_get_completed_form(self, form_id="", fields={}):
        """Get completed form"""
        resp = await self.auth.request(
            "get", f"form-completions/{form_id}", params=fields
        )
        resp.raise_for_status()
        return await resp.json()

    async def async_list_completed_form(self, fields={}):
        """List completed forms
        status = (abandoned, approved, draft, in_progress, pending, rejected, revision_needed)"""
        resp = await self.auth.request("get", "form-completions", params=fields)
        resp.raise_for_status()
        return await resp.json()
