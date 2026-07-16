from openai import OpenAI
from dotenv import load_dotenv
from pydantic import BaseModel
load_dotenv()
import os


class SQLQuery(BaseModel):
    query: str

endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
deployment_name = "gpt-5.1"
api_key = os.getenv("API_KEY")

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

# response = client.responses.create(
#     model=deployment_name,
#     input="France vs Spain Fifa",
# )

schema=f"""
-- public."user" definition

-- Drop table

-- DROP TABLE public."user";

CREATE TABLE public."user" (
	id int4 DEFAULT nextval('"User_id_seq"'::regclass) NOT NULL,
	userid varchar(255) NULL,
	accountid int4 NULL,
	username varchar(255) NULL,
	useremailaddress varchar(255) NULL,
	"role" public."role_type" NULL,
	appinstanceid int4 NULL,
	userphone varchar(20) NULL,
	isactive bool NULL,
	avatar varchar DEFAULT 'https://s3-us-west-2.amazonaws.com/data-design-user-avatar/default-avatar.png'::character varying NULL,
	isalexa bool NULL,
	notification_preference varchar DEFAULT 'email'::character varying NULL,
	sites json NULL,
	"groups" json NULL,
	deleted timestamp NULL,
	roleid int8 NULL,
	"password" varchar NULL,
	verificationcode varchar NULL,
	timezone varchar(255) DEFAULT 'US/Pacific'::character varying NULL,
	alexaemailaddress varchar(255) NULL,
	regions json NULL,
	subregions json NULL,
	complexareas json NULL,
	created timestamp NULL,
	updated timestamp NULL,
	isnationalviewon bool DEFAULT false NULL,
	accommodations _int4 NULL,
	teacherid int8 NULL,
	teachernk varchar(50) NULL,
	access_key varchar NULL,
	secret_access_key varchar NULL,
	availability varchar(255) NULL,
	view_tutoring bool DEFAULT false NULL,
	is_hover_over bool DEFAULT true NULL,
	is_ris bool DEFAULT false NULL,
	is_student_services_coordinator bool DEFAULT false NULL,
	is_504_specialist bool DEFAULT false NULL,
	is_sst_specialist bool DEFAULT false NULL,
	is_sst_504_chairperson bool DEFAULT false NULL,
	is_sped_tech bool DEFAULT false NULL,
	is_program_specialist bool DEFAULT false NULL,
	default_srt_id int8 NULL,
	is_504_tech bool DEFAULT false NULL,
	is_sst_tech bool DEFAULT false NULL,
	is_ost_coordinator bool DEFAULT false NULL,
	is_ost_facilitator bool DEFAULT false NULL,
	is_outlook_token_expired bool DEFAULT false NULL,
	is_el_coordinators bool DEFAULT false NULL,
	school_dash_access bool DEFAULT false NULL,
	allow_site_event bool DEFAULT false NULL,
	is_super_user bool DEFAULT false NULL,
	is_test_coordinator bool DEFAULT false NULL,
	is_admin_user bool DEFAULT false NULL,
	is_data_tech bool DEFAULT false NULL,
	CONSTRAINT "User_pkey" PRIMARY KEY (id)
);
CREATE INDEX user_appinstanceid_index ON public."user" USING btree (appinstanceid);
CREATE INDEX user_id_roleid_idx ON public."user" USING btree (id, roleid);
CREATE INDEX user_useremailaddress ON public."user" USING btree (useremailaddress);

-- Table Triggers

create trigger default_dashboard after
insert
    on
    public."user" for each row execute function dashboard.add_default_dashboard();
create trigger userinsertorupdate after
insert
    or
update
    on
    public."user" for each row execute function ufn.triggerhandlers('user');


-- public."user" foreign keys

ALTER TABLE public."user" ADD CONSTRAINT user_account_accountid_fk FOREIGN KEY (accountid) REFERENCES public.account(accountid);
ALTER TABLE public."user" ADD CONSTRAINT user_appinstance_appinstanceid_fk FOREIGN KEY (appinstanceid) REFERENCES public.appinstance(appinstanceid);
ALTER TABLE public."user" ADD CONSTRAINT user_roleid_fkey FOREIGN KEY (roleid) REFERENCES "configuration"."role"(id);
"""

completion = client.chat.completions.parse(
    model=deployment_name,
    messages=[
        {"role": "system", "content": f"You NL to SQL expert. This is your schema : {schema}"},
        {"role": "user", "content": "I want to get the number of users in the database having not null teacherid"},
    ],
    response_format=SQLQuery
)

event = completion.choices[0].message.parsed

print(event)
print("--------------------------------")
print(completion.model_dump_json(indent=2))
