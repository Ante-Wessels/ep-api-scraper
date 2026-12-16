

# sample_meps = ["111412"]

# first one fake, to test errors and continuation (error 404, goes fast):
# sample_meps = ["9999999999", "111412"]

# good mix functions and media:
# sample_meps = ["118859", "197770", "1909", "124884", "197552", "23699", "97968", "96791", "111412", "5565", "58766", "101039", "28223"]

sample_meps = ["118859", "197770", "1909","23699", "97968", "96791"]

# sample_meps = ["96791"] # 2 facebook

# sample_meps = ["257081"] # http://

# sample_meps = ["118859"] # President EP

# sample_meps = ["197842"] # group disappeared, all have enddates



# could be used for dynamically expanding list of csv output fields (presently other script)
known_platforms = ["MST", "IST", "TWT", "FBW", "BLG", "YTB", "LNK", "TLG", "FBP"]


known_main_api_keys = ['id', 'type', 'identifier', 'label', 'notation_codictPersonId', 'bday', 'hasEmail', 'hasGender', 'hasHonorificPrefix', 'hasMembership', 'citizenship', 'placeOfBirth', 'account', 'familyName', 'givenName', 'homepage', 'img', 'sortLabel', 'upperFamilyName', 'upperGivenName', 'officialFamilyName', 'officialGivenName', 'upperOfficialFamilyName', 'upperOfficialGivenName']



role_labels = {
    "MEMBER_SUBSTITUTE": "Substitute",
    "MEMBER": "Member",
    "CHAIR_VICE": "Vice-Chair",
    "CHAIR": "Chair",
    "CHAIR_CO": "Co-Chair",
    "PRESIDENT_VICE": "Vice-President",
    "PRESIDENT": "President",
}



staff_strings = {
    # PRDE = CDC
    # BCPR = CoP
    # PRCO = CCC
    # M:10 = Member 10th term EP
    "M:10": "",
    "M:11": "",
    "M:12": "",
    "PRES:10 PRES:BCPR PRES:BURO     M:PRDE": "PRES:EP CoP BURO M:CDC",
    "Ch:PRCO   M:10": "Ch:CCC",
    "VP:10    M:BURO": "VP:EP M:BURO",
    "M:BURO M:QUE": "M:QUE BURO",
    "Ch:PRCO": "Ch:CCC",
    "M:PRCO": "M:CCC",
    "M:BCPR": "M:CoP",
    "M:10 M:PRCO": "M:CCC",
    "M:10 M:BCPR": "M:CoP",
    "M:10 M:PRDE": "M:CDC",
    }


# French abbreviations; 10 is 10th term EP
political_bodies_2026_fr = ["PRDE", "BCPR", "PRCO", "BURO", "QUE", "10"]


# political_bodies_2026 = ["QUE", "BURO", "CoP", "CCC", "CDC", "10"]


country_names = {
    "AUT": "Austria",
    "BEL": "Belgium",
    "BGR": "Bulgaria",
    "HRV": "Croatia",
    "CYP": "Cyprus",
    "CZE": "Czechia",
    "DNK": "Denmark",
    "EST": "Estonia",
    "FIN": "Finland",
    "FRA": "France",
    "DEU": "Germany",
    "GRC": "Greece",
    "HUN": "Hungary",
    "IRL": "Ireland",
    "ITA": "Italy",
    "LVA": "Latvia",
    "LTU": "Lithuania",
    "LUX": "Luxembourg",
    "MLT": "Malta",
    "NLD": "Netherlands",
    "POL": "Poland",
    "PRT": "Portugal",
    "ROU": "Romania",
    "SVK": "Slovakia",
    "SVN": "Slovenia",
    "ESP": "Spain",
    "SWE": "Sweden",
}

"""
    "ALB": "Albania",
    "BIH": "Bosnia and Herzegovina",
    "GEO": "Georgia",
    "XKX": "Kosovo",
    "MDA": "Moldova",
    "MNE": "Montenegro",
    "MKD": "North Macedonia",
    "SRB": "Serbia",
    "TUR": "Turkey",
    "UKR": "Ukraine",
"""    




gender_names = {
    "FEMALE": "F",
    "MALE": "M",
}



# some presently unused, at the end
media_table = {
    "TWT": "Twitter",
    "IST": "Instagram",
    "YTB": "Youtube",
    "LKD": "LinkedIn",
    "TLG": "Telegram",
    "BLG": "Blog",
    "MST": "Mastodon",
    "WEB": "Website",
    "FLK": "Flickr",
    "VIM": "Vimeo",
    "TIK": "TikTok",
    "WIK": "Wikipedia",
    "RSS": "RSS",
}


role_abbr = {
    "President": "PRES",
    "Vice-President": "VP",
    "Chair": "Ch",
    "Vice-Chair": "VC",
    "Member": "M",
    "Substitute": "s",
    "Quaestor": "QUE",
}


 
group_pos_short = {
    "MEMBER": "",
    "MEMBER_BUREAU": "M: Bureau",
    "TREASURER_CO": "Co-Treasurer",
    "TREASURER": "Treasurer",
    "CHAIR": "Chair",
    "CHAIR_VICE": "Vice-Chair",
    "CHAIR_CO": "Co-Chair",
    "CHAIR_VICE_BUREAU_TREASURER": "VC-B-Treasurer",
}


gr_sort_str = {
    "Chair": "A",
    "Co-Chair": "A",
    "First Vice-Chair; M: Bureau": "B",
    "Vice-Chair": "C",
    "Treasurer/Vice-Chair; M:Bureau": "C",
    "VC-B-Treasurer": "D",
    "Treasurer": "E",
    "Co-Treasurer": "E",
    "M: Bureau": "F",
    "": "",
}



group_name_en = {
    "Europe of Sovereign Nations Group": "ESN",
    "PfE": "Patriots",
    "PPE": "EPP",
    "Verts/ALE": "Greens/EFA",
    "NI": "NA",
}


groups_2026 = ["Greens/EFA", "Renew", "ESN", "Patriots", "EPP", "ECR", "The Left", "S&D", "NA"]


# 8th parliamentary term, and counting
# updated 2026
committees_2014 = [
    "AFET",
    "DROI",
    "SEDE",
    "DEVE",
    "INTA",
    "BUDG",
    "CONT",
    "ECON",
    "EMPL",
    "ENVI",
    "ITRE",
    "IMCO",
    "TRAN",
    "REGI",
    "AGRI",
    "PECH",
    "CULT",
    "JURI",
    "LIBE",
    "AFCO",
    "FEMM",
    "PETI",
    "SANT",
    "FISC",
    "HOUS",
    "EUDS",
]
