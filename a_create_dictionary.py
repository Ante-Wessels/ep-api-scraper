"""

This file is part of ep-api-scraper

ep-api-scraper is free software: you can redistribute it and/or modify
it under the terms of the GNU Affero General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

ep-api-scraper is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
GNU Affero General Public License for more details.

You should have received a copy of the GNU Affero General Public License
along with ep-api-scraper. If not, see <https://www.gnu.org/licenses/>.

Copyright (C) Ante Wessels.

"""

import re

from a_utils import lookup_ep_id, last_part

from known_emails import get_known_emails

import a_config

from a_data import known_media, known_main_api_keys, group_name_en , gr_sort_str, group_pos_short, media_table, country_names, staff_strings, role_labels, gender_names, role_abbr, committees_2014, groups_2026, political_bodies_2026_fr



import logging
from a_logging_config import setup_logging

logger = logging.getLogger()
setup_logging()


count_com = 0
count_pol = 0
count_groups = 0
count_countries = 0

def create_dictionary(profile):
    """
    the functions write to the dictionary directly
    """
    a_config.list_more = []

    mep_id = profile.get("id", "")
    mep_id = last_part(mep_id)    
    add_basic_info(mep_id, profile)
    add_media(mep_id, profile)
    add_homepage(mep_id, profile)
    add_email(mep_id, profile)
    add_facebook(mep_id, profile)
    get_all_keys(profile)
    
    memberships = profile.get("hasMembership", [])
    add_committees(mep_id, memberships)
    add_political_bodies(mep_id, memberships)
    add_ep_group(mep_id, memberships)
    add_country_and_office(mep_id, memberships)
    add_national_party(mep_id, memberships)
    add_delegations(mep_id, memberships)
    # all_contact_points(mep_id, memberships)
    # at the end:
    add_list_more(mep_id)    


    
    
def add_basic_info(mep_id, profile):
    Full_Name = profile.get("label", "")
    bday = profile.get("bday", "")
    gender = profile.get("hasGender", "")
    gender = last_part(gender)
    gender = gender_names.get(gender, gender)
    honor = profile.get("hasHonorificPrefix", "")
    honor = last_part(honor)
    citizenship = profile.get("citizenship", "")
    citizenship = ensure_list(citizenship)
    citizenship = [last_part(c) for c in citizenship]
    citizenship = " ".join(citizenship)
    citizenship = country_names.get(citizenship, citizenship)
    placeOfBirth = profile.get("placeOfBirth", "")
    familyName = profile.get("familyName", "")
    givenName = profile.get("givenName", "")

    EP_page = "https://www.europarl.europa.eu/meps/en/{0}/".format(mep_id)
    ep_page = "<a href=https://www.europarl.europa.eu/meps/en/{0}/>EP page</a>".format(mep_id)
    
    nested_dict = {
        "ID": mep_id,
        "Full_Name": Full_Name,
        "Honor": honor,
        "First_Name": givenName,
        "Last_Name": familyName,
        "BirthDate": bday,
        "Gender": gender,
        "Citizen": citizenship,
        "placeOfBirth": placeOfBirth,
        "EP_page": EP_page,
        "ep_page": ep_page
    }
    
    a_config.ep_dict[mep_id] = nested_dict



def add_delegations(mep_id, memberships):
    full_string = ""
    full_string_html = ""

    # use list for order
    roles = [
        "def/ep-roles/CHAIR",
        "def/ep-roles/CHAIR_VICE",
        "def/ep-roles/MEMBER",
        "def/ep-roles/MEMBER_SUBSTITUTE",
    ]

    valid_classifications = {
        "def/ep-entities/DELEGATION_PARLIAMENTARY_ASSEMBLY",
        "def/ep-entities/DELEGATION_PARLIAMENTARY",
        "def/ep-entities/DELEGATION_JOINT_COMMITTEE",
    }

        
    for role in roles:
        current_orgs = [
        m.get("organization", [])
        for m in memberships
        if "endDate" not in m.get("memberDuring", {})
        and m.get("role", "") == role
        and m.get("membershipClassification", "") in valid_classifications
        and m.get("organization", "") is not None
        ]
        
        current_orgs = [o.replace("org/", "") for o in current_orgs]
        abbr_list = [lookup_ep_id(o) for o in current_orgs]

        abbr_list = sorted(abbr_list)
        abbr_list = [d.lower() for d in abbr_list]
        role = last_part(role)
        role = role_labels.get(role, role.replace("_", " ").title())
        short_role = role_abbr.get(role, role)

        html_list = [get_del_link(i, short_role) for i in abbr_list]
        abbr_list = [f"{short_role}:{i}" for i in abbr_list]
        abbr_str = " ".join(abbr_list)
        html_string = " ".join(html_list)
        full_string = full_string + " " + abbr_str
        full_string_html = full_string_html + " " + html_string

    full_string_html = full_string_html.strip()
    full_string = full_string.strip()
    a_config.ep_dict[mep_id]["Delegations"] = full_string
    a_config.ep_dict[mep_id]["delegations"] = full_string_html


    

def add_homepage(mep_id, profile):
    homepage = profile.get("homepage", [])
    if isinstance(homepage, str):
        homepage = [homepage]

    homepage = tidy_url_list(homepage)
    write_media(mep_id, homepage, "Homepage")


def add_political_bodies(mep_id, memberships):
    full_string = ""
    st_sort_string = ""
    global count_pol
    
    roles = [
        "def/ep-roles/PRESIDENT",
        "def/ep-roles/PRESIDENT_VICE",
        "def/ep-roles/CHAIR",
        "def/ep-roles/CHAIR_CO",
        "def/ep-roles/CHAIR_VICE",
        "def/ep-roles/MEMBER",
        "def/ep-roles/MEMBER_SUBSTITUTE",
    ]

    valid_classifications = {
        "def/ep-entities/GOVERNING_BODY",
        "def/ep-entities/EU_INSTITUTION",
    }
        
    for role in roles:
        current_orgs = [
        m.get("organization")
        for m in memberships
        if "endDate" not in m.get("memberDuring", {})
        and m.get("role") == role
        and m.get("membershipClassification") in valid_classifications
        and m.get("organization") is not None
        ]

        current_orgs = [o.replace("org/", "") for o in current_orgs]
        abbr_list = [lookup_ep_id(o) for o in current_orgs]
        abbr_list = sorted(abbr_list)
        # sorting needed as positions can change, triggering changes reports
        # still the french abbreviations
        for i in abbr_list:
             a_config.political_bodies_now_fr.add(i)
             count_pol +=1

        role = last_part(role)
        role = role_labels.get(role, role.replace("_", " ").title())
        short_role = role_abbr.get(role, role)
        

        abbr_list = [f"{short_role}:{i}" for i in abbr_list]
        abbr_str = " ".join(abbr_list)
        full_string = full_string + " " + abbr_str

    full_string = full_string.strip()
    # translation to English abbreviations here:
    full_string = staff_strings.get(full_string, full_string)

    st_sort_string = sort_staff(full_string)
    a_config.ep_dict[mep_id][f"Political_bodies"] = full_string
    a_config.ep_dict[mep_id][f"PBs"] = st_sort_string
        

    

def add_committees(mep_id, memberships):
    global count_com
    roles = [
        "def/ep-roles/CHAIR",
        "def/ep-roles/CHAIR_VICE",
        "def/ep-roles/MEMBER",
        "def/ep-roles/MEMBER_SUBSTITUTE",
    ]

    valid_classifications = {
        "def/ep-entities/COMMITTEE_PARLIAMENTARY_STANDING",
        "def/ep-entities/COMMITTEE_PARLIAMENTARY_TEMPORARY",
        "def/ep-entities/COMMITTEE_PARLIAMENTARY_SPECIAL",
        }
    
    for role in roles:
        current_orgs = [
        m.get("organization")
        for m in memberships
        if "endDate" not in m.get("memberDuring", {})
        and m.get("role") == role
        and m.get("membershipClassification") in valid_classifications
        and m.get("organization") is not None
        ]

        current_orgs = [o.replace("org/", "") for o in current_orgs]
        abbr_list = [lookup_ep_id(o) for o in current_orgs]

        abbr_list = sorted(abbr_list)
        # sorting needed as positions can change, triggering changes reports
        for i in abbr_list:
            a_config.committees_now.add(i)
            count_com +=1
            
            

        role = last_part(role)
        role = role_labels.get(role, role.replace("_", " ").title())        
        a_config.ep_dict[mep_id][role] = " ; ".join(abbr_list)  # for special-[date].csv
        a_config.ep_dict[mep_id][f"{role}_"] = "   ".join(abbr_list)  # for EP-[date].csv
        html_list = [get_com_link(i) for i in abbr_list]
        a_config.ep_dict[mep_id][f"{role.lower()}"] = " ".join(html_list)  # for EP-[date].html

        
def add_country_and_office(mep_id, memberships):
    """
    represents country, note the api also has citizenship
    this API dict also has phones, buildings and offices
    """
    global count_countries
    represents_list = [
        m
        for m in memberships
        if m.get("represents") is not None
        if "endDate" not in m.get("memberDuring", {})
    ]

    
    if len(represents_list) > 0:
        represents_dict = represents_list[0]
        count_countries += 1
    else:
        represents_dict = {}
        logger.warning(f"mep {mep_id} no current country?")

    represents = represents_dict.get("represents", [])
    represents = " ".join(represents)
    represents = last_part(represents)
    represents = country_names.get(represents, represents)
    a_config.ep_dict[mep_id]["Country"] = represents
    a_config.countries_now.add(represents)

    citizenship = a_config.ep_dict[mep_id]["Citizen"]
    if represents != citizenship:
        logger.info(f"mep: {mep_id}: represents/country: {represents}; citizenship: {citizenship}")

    
    contact_info = represents_dict.get("contactPoint", [])
    if len(contact_info) > 0:
        add_office(mep_id, contact_info[0])

    if len(contact_info) > 1:
        add_office(mep_id, contact_info[1])

    if len(contact_info) > 2:
        logger.info(f"mep {mep_id} more than two contactPoints (offices)")


    
def add_office(mep_id, contact_info):
    office = contact_info.get("officeAddress", "")
    building = contact_info.get("hasSite", "")
    building = last_part(building)
    phone = contact_info.get("hasTelephone", {}).get("id", "")
    phone = format_phone(phone.replace("tel/", ""))
    if phone.startswith("+32"):
         a_config.ep_dict[mep_id]["PhoneBrussels"] = phone
         a_config.ep_dict[mep_id]["OfficeBrussels"] = f"{building} {office}"
    if phone.startswith("+33"):
         a_config.ep_dict[mep_id]["PhoneStrasbourg"] = phone
         a_config.ep_dict[mep_id]["OfficeStrasbourg"] = f"{building} {office}"



def add_national_party(mep_id, memberships):
    classification = "def/ep-entities/NATIONAL_POLITICAL_GROUP"

    party_list = [
    m.get("organization", "")
    for m in memberships
    if m.get("membershipClassification") == classification        
    if "endDate" not in m.get("memberDuring", {})
    and m.get("organization") is not None
    ]

    party = " ".join(party_list)
    party = party.replace("org/", "")
    party = lookup_ep_id(party)
    a_config.ep_dict[mep_id][f"Party"] = party
        

def add_ep_group(mep_id, memberships):
    global count_groups
    gps = ""
    classification = "def/ep-entities/EU_POLITICAL_GROUP"

    group_list = [
        m
        for m in memberships
        if m.get("membershipClassification") == classification
        if "endDate" not in m.get("memberDuring", {})
        and m.get("organization") is not None
    ]

    if len(group_list) > 0:
        group_dict = group_list[0]
        count_groups +=1
    else:
        group_dict = {}
        logger.warning(f"mep {mep_id} no current group?")
    org = group_dict.get("organization", "")
    role = group_dict.get("role", "")

    org = org.replace("org/", "")
    org = lookup_ep_id(org)
    org = group_name_en.get(org, org)
    role = role.replace("def/ep-roles/", "")

    if role in group_pos_short:
        role = group_pos_short[role]
    if role in gr_sort_str:
        gps = gr_sort_str[role]
        # print(f"gps: {gps}")
    if role not in gr_sort_str:
        logger.info(f"group role not in gr_sort_str {role}")

    a_config.ep_dict[mep_id]["Group"] = org
    a_config.ep_dict[mep_id]["Group_role"] = role
    a_config.ep_dict[mep_id]["gps"] = gps
    
    a_config.groups_now.add(org)
    

        

def add_email(mep_id, profile):
    email3 = ""
    emails = profile.get("hasEmail", [])
    if isinstance(emails, str):
        emails = [emails]
    
    email1 = emails[0] if len(emails) > 0  else ""
    email1 = email1.replace("mailto:", "")
    email2 = emails[1] if len(emails) > 1  else ""
    email2 = email2.replace("mailto:", "")

    
    if email1:
        a_config.count_emails += 1
        if email1 not in get_known_emails(mep_id):
            logger.info(f'new email:   "{mep_id}": "{email1}"')

    if email2:
        a_config.count_2nd_emails += 1
        logger.debug(f"second email {mep_id} {email2}")

    if not email1:
        email3 = get_known_emails(mep_id)        
        if email3:
            a_config.count_imported_emails += 1
            # logger.debug(f" known emails imported: {mep_id}  {email1}")
        if not email3:
            logger.info(f"no email: {mep_id}")

    a_config.ep_dict[mep_id]["Mail1"] = email1
    a_config.ep_dict[mep_id]["known e"] = email3
    a_config.ep_dict[mep_id]["Mail2"] = email2

    if email2:
        SEP = "<br>"
    else:
        SEP = ""

    a_config.ep_dict[mep_id]["emails"] = (
        "<a href=mailto:{0}>{0}</a>{1}<a href=mailto:{2}>{2}</a>".format(
            email1, SEP, email2
        ).replace("<a href=mailto:></a>", "")
    )



def add_facebook(mep_id, profile):
    """
    facebook has its own function, as it has three classifications
    """
    valid_classifications = {
        "http://publications.europa.eu/resource/authority/address-type/FBP",
        "http://publications.europa.eu/resource/authority/address-type/FBW",
        "http://publications.europa.eu/resource/authority/address-type/FBK",
    }

    list_social = [
        a.get("id")
        for a in profile.get("account", [])
        if a.get("dcterms_type", "") in valid_classifications
        and a.get("id") is not None
        ]

    list_social = tidy_url_list(list_social)
    write_media(mep_id, list_social, "Facebook")







def add_media(mep_id, profile):
    """ API uses labels like IST and MST, but Facebook has 3: FBW, FBP, FBK
        This function sweeps up Facebook as well, but to avoid issues, Facebook also has it own function
    """
    accounts = profile.get("account", [])
    
    for a in accounts:
        list_social = ensure_list(a.get("id"))
        medium = a.get("dcterms_type", "")
        medium = last_part(medium)

        list_social = tidy_url_list(list_social)
        
        if medium and medium not in a_config.platforms_today:
            a_config.platforms_today.append(medium)

        write_media(mep_id, list_social, medium)    


def write_media(mep_id, list_social, medium):
        if len(list_social) >= 1:
            key = get_field_names(medium)
            a_config.ep_dict[mep_id][key] = list_social[0]
            key_h = key.lower()
            a_config.ep_dict[mep_id][key_h] = get_media_link(list_social[0], medium)

        if len(list_social) >= 2:
            key = f"{get_field_names(medium)}2"
            # logger.info(f"mep {mep_id} 2 socials {key}")
            a_config.ep_dict[mep_id][key] = list_social[1]
            key_h = key.lower()
            a_config.ep_dict[mep_id][key_h] = get_media_link(list_social[1], medium)

        # Overflow goes into More (haven't seen it happen yet)
        a_config.list_more.extend(list_social[2:])


def add_list_more(mep_id):
    """ overflow, run at the end """
    a_config.ep_dict[mep_id]["More"] = " ".join(a_config.list_more)
    html_list = [get_media_link(m, "More") for m in a_config.list_more]
    a_config.ep_dict[mep_id]["more"] = ", ".join(html_list)


def post_extraction():
    global count_com
    global count_pol
    global count_groups
    global count_countries

    missing_com = [x for x in committees_2014 if x not in a_config.committees_now]
    if len(missing_com) > 0:
        logger.warning(f"sample or missing committees? {missing_com}")
    committees_new = [x for x in a_config.committees_now if x not in committees_2014]
    if len(committees_new) > 0:
        logger.info(f"new or temporary committees? {committees_new}")
    
    countries_2026 = list(country_names.values())
    missing_countries = [x for x in countries_2026 if x not in a_config.countries_now]
    if len(missing_countries) > 0:
        logger.warning(f"sample or missing countries? {missing_countries}")    
    countries_new = [x for x in a_config.countries_now if x not in countries_2026]
    if len(countries_new) > 0:
        logger.warning(f"new country? {countries_new}")
    
    missing_groups = [x for x in groups_2026 if x not in a_config.groups_now]
    if len(missing_groups) > 0:
        logger.warning(f"sample or missing groups? {missing_groups}")
    groups_new = [x for x in a_config.groups_now if x not in groups_2026]
    if len(groups_new) > 0:
        logger.info(f"new or temporary groups? {groups_new}")
    
    
    missing_pol = [x for x in political_bodies_2026_fr if x not in a_config.political_bodies_now_fr]
    if len(missing_pol) > 0:
        logger.warning(f"sample or missing political bodies (FR)? {missing_pol}")
    pol_new = [x for x in a_config.political_bodies_now_fr if x not in political_bodies_2026_fr]
    if len(pol_new) > 0:
        logger.info(f"new political bodies (FR)? {pol_new}")
    
    # logger.info(f"platforms today: {a_config.platforms_today}")
    # new_medium, could be used for dynamic csv field creation:
    new_medium = [x for x in a_config.platforms_today if x not in known_media]
    if new_medium:
        logger.warning(f"new social medium: {new_medium}")
    # logger.info(f"all main EP API keys: {a_config.all_keys}")
    new_api_key = [x for x in a_config.keys_today if x not in known_main_api_keys]
    if new_api_key:
        logger.warning(f"new api key: {new_api_key}")

    logger.info(f"emails found: {a_config.count_emails}")
    logger.info(f"imported known emails: {a_config.count_imported_emails}")
    total_e = a_config.count_emails + a_config.count_imported_emails
    logger.info(f"emails total: {total_e}")
    logger.info(f"2nd emails found: {a_config.count_2nd_emails}")

    logger.info(f"countries membership: {count_countries}")
    logger.info(f"groups membership: {count_groups}")
    logger.info(f"committees membership: {count_com}")
    logger.info(f"political bodies membership: {count_pol}")    
    

def get_field_names(code):
    return media_table.get(code, code)
    

def ensure_list(value):
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]
                

def get_media_link(sm_url, key_sm):
    return f"<a href={sm_url}>{key_sm}</a>"                


def get_com_link(i):
    return f"<a href=https://www.europarl.europa.eu/committees/en/{i}>{i}</a>"


def get_del_link(i, short_role):
    return f"{short_role}:<a href=https://www.europarl.europa.eu/delegations/en/{i}>{i}</a>"


def get_all_keys(profile):
    """
    get all main EP API keys
    """
    key_list = list(profile.keys())
    keys_to_add = [x for x in key_list if x not in a_config.keys_today]
    a_config.keys_today = a_config.keys_today + keys_to_add
        

def all_contact_points(mep_id, memberships):

    # anywhere, not just in represents
    m_dicts = [
       m.get("contactPoint")
       for m in memberships
       if m.get("contactPoint") is not None
    ]
    m_dicts = [b for b in m_dicts if b]
    print(f"all contactPoints: {m_dicts}")
    # if len(m_dicts) > 2:
        # print(f"mep {mep_id} more than 2 contactPoints")




pattern_phone = re.compile(
    r"""
    ^00
    (?P<country>\d{2})
    (?P<area>\d)
    (?P<exchange>\d{3})
    (?P<number>\d+)
    $
""",
    re.VERBOSE,
)


def  format_phone(raw):
    m = pattern_phone.match(raw)
    if not m:
        return raw  # or None, or raise

    return f"+{m['country']}-{m['area']}-{m['exchange']}-{m['number']}"



def tidy_url_list(url_list):
    url_list = [x.replace("http://", "https://") for x in url_list]

    if len(url_list) > 1:
        if url_list[0] == url_list[1]:
            del url_list[1]

    return url_list



def sort_staff(s):
    """
    Sort staff based on their roles.
    """
    sorting_dict = {
        "PRES:EP": "A",
        "VP:EP": "B",
        "M:QUE": "C",
        "M:BURO": "C",
        "M:CoP": "D",
        "Ch:CCC": "E",
        "M:CCC": "F",
        "Ch:CDC": "G",
        "M:CDC": "H",
    }

    for key, value in sorting_dict.items():
        if key in s:
            return value

    return ""  # no key: empty

