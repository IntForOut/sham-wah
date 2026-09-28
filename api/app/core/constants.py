ASSET_TYPES = [
    "Dataset",
    "DataService",
    "ScientificPaper",
    "Process",
    "TechnicalDocument",
    "DatasetSeries",
    "UserFeedback",
    "Catalog"
]

ASSET_RELATIONSHIPS = [
    "represents",
    "affords",
    "publisher",
    "location",
    "issued",
    "seeAlso",
    "homepage",
    "creator",
    "source",
    "relatedIdentifier",
    "publicationYear",
    "subject",
]


CONCEPT_LABEL = [
    "HumanActivity",
    "AnimalActivity"
]


###################################################

# ASSET_TYPE_MAP = {
#     "Dataset":        "ns1__Dataset",
#     "DataService":    "ns1__DataService",
#     "ScientificPaper":"ns4__ScientificPaper",
#     "Process":        "ns4__Process",
#     "DatasetSeries":  "ns1__DatasetSeries",
#     "UserFeedback":   "ns4__UserFeedback",
#     "Catalog":        "ns1__Catalog",
#     "TechnicalDocument":"ns2__TechnicalDocument",
# }

# CONCEPT_LABEL_MAP = {
#     "Hiking":             "ns2__Hiking",
#     "HumanActivity":      "ns3__HumanActivity",
#     "PopulationFootprint":"ns2__PopulationFootprint",
#     "Sentier":            "ns2__Sentier",
#     "ReservesNaturelles": "ns2__ReservesNaturelles",
#     "AnimalActivity":      "ns2__AnimalActivity",
# }

# ASSET_TYPE_MAP_INV = {v: k for k, v in ASSET_TYPE_MAP.items()}

IGNORED_LABELS = {"Resource", "owl__NamedIndividual"}
