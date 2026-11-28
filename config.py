
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
BOT_NAME = os.getenv(
    "BOT_NAME",
    "KSHATRIYA PAN ASSISTANT"
)

INCOME_TAX_URL = (
    "https://eportal.incometax.gov.in/"
    "iec/foservices/#/pre-login/instant-e-pan"
)

PROTEAN_URL = (
    "https://onlineservices.proteantech.in/"
    "paam/requestAndDownloadEPAN.html"
)

VERIFY_PAN_URL = (
    "https://eportal.incometax.gov.in/"
    "iec/foservices/#/pre-login/verifyYourPAN"
)
