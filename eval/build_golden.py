"""Builds golden_v1_dev/test.jsonl (DRAFTS, verified=false) from question specs below.
Evidence sentences are extracted by code from documents.text and must exist verbatim (else the build fails),
so gold_evidence can never be invented. A human still has to review every question: see datasets/REVIEW.md.
Usage: python eval/build_golden.py   (needs the documents table; doc ids come from the DB titles)"""
import json
import random
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
from app.db import connect  # noqa: E402

OUT = Path(__file__).resolve().parent / "datasets"

# doc keys -> title (resolved to ids from the DB, so it works on any machine)
DOCS = {1: "DICGC – Deposit Insurance FAQs", 3: "DICGC – Information Leaflet 2024-25",
        4: "RBI – FAQs on Master Direction on KYC (June 2025)",
        5: "RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)",
        13: "RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)",
        15: "RBI – FAQs on Prepaid Payment Instruments (PPIs)", 16: "RBI – FAQs on Card Transactions",
        17: "RBI – Charter of Customer Rights (press release)"}

DI, KY, OM, CH, CA, PP = "deposit_insurance", "kyc", "ombudsman", "customer_rights", "cards", "prepaid_payments"
# fact: (category, expected_answer, [(doc_key, anchor phrase copied from the document)])
FACTS = {
 "d_banks": (DI, "All commercial banks (including foreign bank branches, local area banks, RRBs) and all co-operative banks are insured by DICGC.", [(1, "All commercial banks including branches of foreign banks functioning in India")]),
 "d_coop": (DI, "Yes, at present all co-operative banks are covered by DICGC.", [(1, "At present all co-operative banks are covered by the DICGC.")]),
 "d_pcs": (DI, "No, primary cooperative societies are not insured by DICGC.", [(1, "Primary cooperative societies are not insured by the DICGC.")]),
 "d_types": (DI, "All deposits such as savings, fixed, current and recurring deposits, except some excluded types.", [(1, "The DICGC insures all deposits such as savings, fixed, current, recurring")]),
 "d_excl": (DI, "Deposits of foreign and Central/State governments, inter-bank deposits and amounts due on deposits received outside India are not insured.", [(1, "Deposits of Central/State Governments")]),
 "d_limit": (DI, "Up to Rs 5,00,000 (5 lakh) per depositor per bank, for principal and interest together.", [(1, "Each depositor in a bank is insured upto a maximum of"), (3, "each depositor in a bank is insured upto a maximum of")]),
 "d_branches": (DI, "No. Deposits in different branches of the same bank are aggregated and the maximum cover is Rs 5 lakh.", [(1, "The deposits kept in different branches of a bank are aggregated")]),
 "d_example": (DI, "Rs 4,99,000 would be insured (principal plus accrued interest, within the Rs 5 lakh limit).", [(1, "the total amount insured by the DICGC would be")]),
 "d_multibank": (DI, "Yes. The insurance limit is applied separately to the deposits in each bank.", [(1, "deposit insurance coverage limit is applied separately to the deposits in each bank")]),
 "d_premium": (DI, "The insured bank pays the premium entirely; it is not charged to depositors.", [(1, "Deposit insurance premium is borne entirely by the insured bank.")]),
 "d_liq": (DI, "DICGC pays the liquidator the claim amount (up to Rs 5 lakh per depositor) within two months of receiving the claim list.", [(1, "DICGC is liable to pay to the liquidator the claim amount of each depositor up to Rupees five lakhs within two months")]),
 "d_compulsory": (DI, "No. The deposit insurance scheme is compulsory and no bank can withdraw from it.", [(1, "The deposit insurance scheme is compulsory")]),
 "d_aid90": (DI, "Within 90 days, if the bank submits the depositor list within 45 days of the directions.", [(1, "within 90 days, subject to submission of a list")]),
 "d_45": (DI, "Within 45 days from the date of imposition of AID.", [(1, "within 45 days from the date of imposition of AID")]),
 "d_willing": (DI, "The duly signed willingness form, with attested copies of officially valid documents.", [(1, "furnish the duly signed willingness form")]),
 "d_joint": (DI, "Yes. Joint accounts where the names are in a different order or the persons differ are treated as different capacity, each insured separately up to Rs 5 lakh.", [(1, "considered as held in the different capacity and different right")]),
 "d_setoff": (DI, "Yes. Banks can set off their dues from deposits, and insurance is available after netting such dues.", [(1, "Banks have the right to set off their dues")]),
 "d_email": (DI, "Email dicgc.complaints@rbi.org.in.", [(1, "dicgc.complaints@rbi.org.in")]),
 "d_list": (DI, "The list of insured banks is published on the DICGC website.", [(3, "The list of insured banks is published on the DICGC website")]),
 "d_samecap": (DI, "Yes. Funds held in the same type of ownership at the same bank are added together; different ownership or separate banks are insured separately.", [(1, "All funds held in the same type of ownership at the same bank are added together")]),
 "d_sole": (DI, "Yes. The proprietary-concern deposit and the individual deposit are aggregated, up to Rs 5 lakh.", [(1, "the deposit held in the name of the proprietary concern")]),
 "k_what": (KY, "KYC is a process by which a bank obtains and verifies a customer's identity, address, nature of business and financial status.", [(4, "KYC is a process by which a Regulated Entity"), (5, "केवाईसी एक ऐसी प्रक्रिया है जिसके द्वारा एक विनियमित संस्था")]),
 "k_mand": (KY, "Yes, KYC is mandatory when starting an account-based relationship and in other specified situations.", [(4, "Yes, KYC is mandatorily required to be carried out"), (5, "हाँ, केवाईसी अनिवार्य रूप से किया जाना है")]),
 "k_walkin": (KY, "A person who has no account-based relationship with the bank but does transactions with it.", [(4, "means a person who does not have an account-based relationship with the RE"), (5, "का अर्थ ऐसे व्यक्ति से है जिसका आरई के साथ खाता-आधारित संबंध नहीं है")]),
 "k_each": (KY, "No. An existing KYC-compliant customer need not resubmit KYC documents for another account with the same bank.", [(4, "if an existing KYC compliant customer of an RE desires to open another account"), (5, "उसी आरई में दूसरा खाता खोलना चाहता है")]),
 "k_docs": (KY, "An officially valid document (OVD) or equivalent e-document for identity/address, plus the other documents listed (such as PAN/Form 60, photograph).", [(4, "Following documents are required for opening of an account by an individual"), (5, "किसी व्यक्ति द्वारा खाता खोलने के लिए निम्नलिखित दस्तावेज़ आवश्यक हैं")]),
 "k_small": (KY, "Yes, the customer can open a 'Small Account' by giving a self-attested photograph and other prescribed details.", [(4, "does not possess an OVD"), (5, "यदि किसी ग्राहक के पास ओवीडी नहीं है")]),
 "k_chennai": (KY, "Yes, by submitting a 'deemed to be OVD' as proof of current address, then updating the OVD within the prescribed time.", [(4, "can open an account with a RE by submitting"), (5, "आरई में खाता खोल सकता है")]),
 "k_name": (KY, "Submit the OVD with the earlier name along with the Gazette notification or marriage certificate showing the name change.", [(4, "an OVD containing the earlier name along with a copy of the Gazette notification"), (5, "पूर्ववर्ती नाम का एक ओवीडी के साथ राजपत्र अधिसूचना की एक प्रति")]),
 "k_aadhaar": (KY, "No, Aadhaar is not mandatory for KYC, except where the customer wants to receive benefits or subsidies under notified schemes.", [(4, "in case the customer is desirous of receiving any benefit or subsidy"), (5, "नहीं। तथापि, यदि ग्राहक आधार")]),
 "k_branch": (KY, "No. KYC done by one branch remains valid for transfer to another branch of the same bank.", [(4, "KYC verification once done by one branch/ office of the RE shall be valid"), (5, "एक बार किया गया केवाईसी सत्यापन")]),
 "k_jointacc": (KY, "Yes. All account holders of a joint account must submit the KYC documents.", [(4, "shall be submitted by all account holders of a joint account"), (5, "संयुक्त खाते के सभी खाताधारकों द्वारा आरई को प्रस्तुत किए जाएंगे")]),
 "k_kycid": (KY, "A unique number or code assigned to a customer by the Central KYC Records Registry (CKYCR).", [(4, "KYC Identifier means the unique number or code assigned to a customer of an RE by the Central KYC Records Registry"), (5, "केवाईसी पहचानकर्ता का अर्थ है केंद्रीय केवाईसी रिकॉर्ड रजिस्ट्री")]),
 "k_consent": (KY, "Yes, the bank must obtain the customer's explicit consent to use the KYC Identifier.", [(4, "explicit consent to use his"), (5, "सीकेवाईसीआर से केवाईसी रिकॉर्ड डाउनलोड करने के लिए ग्राहक के केवाईसी पहचानकर्ता का उपयोग")]),
 "k_vcip": (KY, "V-CIP is an alternate customer identification method using video and facial recognition.", [(4, "V-CIP is an alternate method of customer identification with facial recognition")]),
 "k_blink": (KY, "No. Specific gestures like blinking, smiling or frowning are not mandatory for the liveness check.", [(4, "are not mandatory for liveness check")]),
 "k_periodic": (KY, "Banks must keep KYC records up to date as part of ongoing due diligence.", [(4, "as part of ongoing due diligence process")]),
 "k_ack": (KY, "Yes. The bank shall give an acknowledgement after receiving updated KYC information or self-declaration.", [(4, "it shall provide an acknowledgement to this effect to the customer")]),
 "o_what": (OM, "RB-IOS 2026 is a cost-free, expeditious and non-adversarial grievance redress mechanism for complaints about deficiency in service by regulated entities.", [(13, "is a cost-free, expeditious and non-adversarial alternate grievance redress mechanism")]),
 "o_inforce": (OM, "It comes into force from July 1, 2026.", [(13, "It comes into force with effect from July 1, 2026.")]),
 "o_replaces": (OM, "It replaces the Reserve Bank - Integrated Ombudsman Scheme, 2021.", [(13, "RB-IOS, 2026 replaces the Reserve Bank - Integrated Ombudsman Scheme, 2021.")]),
 "o_file": (OM, "Online through the CMS portal at https://cms.rbi.org.in, by email to crpc@rbi.org.in, or by post to the CRPC in Chandigarh.", [(13, "Online: through the CMS portal at https://cms.rbi.org.in.")]),
 "o_email": (OM, "Send the complaint to crpc@rbi.org.in.", [(13, "by sending the complaint to crpc@rbi.org.in")]),
 "o_post": (OM, "Centralised Receipt and Processing Centre, Reserve Bank of India, Central Vista, Sector 17, Chandigarh - 160017.", [(13, "Centralised Receipt and Processing Centre, Reserve Bank of India, Central Vista, Sector 17, Chandigarh")]),
 "o_toll": (OM, "Toll free number 14448 (IVRS available 24x7).", [(13, "The IVRS facility on Toll Free No. 14448")]),
 "o_fee": (OM, "No. There is no charge or fee for filing or resolving complaints.", [(13, "There is no charge or fee for filing or resolving complaints")]),
 "o_wait": (OM, "If the entity has not replied within 30 days (or the time set by RBI/NPCI/card network guidelines, whichever is higher), or you are dissatisfied with the reply.", [(13, "has not received any reply within 30 days")]),
 "o_comp": (OM, "Up to Rs 30 lakh for consequential loss.", [(13, "has the power to provide compensation up to Rs 30 lakh")]),
 "o_appeal": (OM, "Within 30 days from the date of receipt of the Award.", [(13, "may file an appeal before the Appellate Authority within 30 days from the date of receipt of the Award")]),
 "o_cover": (OM, "Banks, certain NBFCs, non-bank Prepaid Payment Instrument issuers and Credit Information Companies.", [(13, "The major categories covered are banks")]),
 "c_five": (CH, "Fair treatment; transparency, fair and honest dealing; suitability; privacy; grievance redress and compensation.", [(17, "Right to Fair Treatment")]),
 "cd_types": (CA, "Three types: debit, credit and prepaid cards.", [(16, "There are three types of cards")]),
 "cd_limits": (CA, "The card issuer decides the limits for ATM cash withdrawal and purchases; the cardholder can set limits within them.", [(16, "The limits on cash withdrawal at ATMs and for purchase of goods and services are decided by the card issuer.")]),
 "p_unauth": (PP, "Bank PPI issuers follow RBI circulars on limiting customer liability in unauthorised electronic banking transactions.", [(15, "Bank PPI issuers shall be guided by RBI circulars")]),
}

EN = {
 "d_banks": "Which banks are covered by DICGC deposit insurance?", "d_coop": "Are co-operative banks covered under deposit insurance?",
 "d_pcs": "Are primary co-operative societies insured by DICGC?", "d_types": "What kinds of deposits does DICGC insure?",
 "d_excl": "Which deposits are not covered by deposit insurance?", "d_limit": "What is the maximum amount insured per depositor in a bank?",
 "d_branches": "If I have accounts in different branches of the same bank, is the insurance limit counted per branch?",
 "d_example": "If my principal is Rs 4,95,000 and the interest is Rs 4,000, how much is insured?",
 "d_multibank": "I have deposits in two different banks. Is each one insured separately?",
 "d_premium": "Who pays the deposit insurance premium, the bank or the depositor?",
 "d_liq": "How long does DICGC take to pay the claim amount when a bank goes into liquidation?",
 "d_compulsory": "Can a bank opt out of deposit insurance?",
 "d_aid90": "Within how many days must DICGC settle claims when a bank is placed under All-Inclusive Directions?",
 "d_45": "How many days does a bank under All-Inclusive Directions have to submit the list of depositors?",
 "d_willing": "What form must depositors submit to claim insurance money from a bank under All-Inclusive Directions?",
 "d_joint": "Are joint accounts with the names in a different order insured separately?",
 "d_setoff": "Can the bank adjust my loan dues against my deposit before insurance is paid?",
 "d_email": "What is the email address to complain to DICGC?", "d_list": "How do I find out whether my bank is insured by DICGC?",
 "d_samecap": "Are all my funds held in the same type of ownership at one bank added together for insurance?",
 "d_sole": "Is a deposit in my sole proprietorship's name added to my personal deposit for the insurance limit?",
 "k_what": "What is KYC?", "k_mand": "Is KYC mandatory?", "k_walkin": "Who is a walk-in customer?",
 "k_each": "Do I have to submit KYC documents again for each new account with the same bank?",
 "k_docs": "What documents are required to open a bank account as an individual?",
 "k_small": "I don't have any officially valid document. Can I still open a bank account?",
 "k_chennai": "My ID has a Delhi address but I live in Chennai. Can I open an account in Chennai?",
 "k_name": "My name changed and my ID does not show the new name. How can I open an account?",
 "k_aadhaar": "Is Aadhaar number mandatory for KYC?", "k_branch": "Do I need fresh KYC if I transfer my account to another branch of the same bank?",
 "k_jointacc": "Is KYC required for all holders of a joint account?", "k_kycid": "What is a KYC Identifier?",
 "k_consent": "Does the bank need my consent to open an account using my KYC Identifier?",
 "k_vcip": "What is Video-based Customer Identification Process (V-CIP)?",
 "k_blink": "Is blinking or making facial gestures mandatory during video KYC?",
 "k_periodic": "Why does my bank ask for KYC documents again when I already submitted them?",
 "k_ack": "Do I get an acknowledgement after submitting documents for KYC updation?",
 "o_what": "What is the RBI Integrated Ombudsman Scheme 2026?", "o_inforce": "From which date does the RBI Integrated Ombudsman Scheme 2026 come into force?",
 "o_replaces": "Which earlier scheme does RB-IOS 2026 replace?", "o_file": "How can I file a complaint with the RBI Ombudsman?",
 "o_email": "To which email address should I send a complaint under the Ombudsman scheme?",
 "o_post": "What is the postal address of the RBI Centralised Receipt and Processing Centre?",
 "o_toll": "What is the toll-free number of the RBI contact centre?", "o_fee": "Do I have to pay any fee to file a complaint with the RBI Ombudsman?",
 "o_wait": "How long must I wait for my bank to reply before I can approach the RBI Ombudsman?",
 "o_comp": "What is the maximum compensation the RBI Ombudsman can award for consequential loss?",
 "o_appeal": "Within how many days can I appeal against an Ombudsman Award?",
 "o_cover": "Which regulated entities are covered under the Ombudsman scheme?",
 "c_five": "What are the five basic rights in the RBI Charter of Customer Rights?", "cd_types": "What are the different types of cards?",
 "cd_limits": "Who decides the ATM cash withdrawal limit on a card?", "p_unauth": "What protection do I have for unauthorised transactions on a bank-issued prepaid instrument?",
}
EN_KEYS = list(EN)[:]  # 53 English answerable questions (order above)

HI = {
 "k_what": "केवाईसी (अपने ग्राहक को जानिए) क्या होता है?", "k_mand": "क्या बैंक खाता खोलने के लिए केवाईसी कराना ज़रूरी है?",
 "k_walkin": "वॉक-इन ग्राहक किसे कहते हैं?", "k_each": "क्या एक ही बैंक में हर नया खाता खोलने पर दोबारा केवाईसी दस्तावेज़ देने पड़ते हैं?",
 "k_docs": "बैंक खाता खोलने के लिए कौन से दस्तावेज़ चाहिए?", "k_small": "अगर मेरे पास कोई मान्य पहचान दस्तावेज़ नहीं है तो क्या मैं बैंक खाता खोल सकता हूँ?",
 "k_name": "नाम बदल गया है और आईडी में नया नाम नहीं है, तो खाता कैसे खुलेगा?", "k_aadhaar": "क्या केवाईसी के लिए आधार नंबर देना अनिवार्य है?",
 "k_branch": "खाता एक शाखा से दूसरी शाखा में ट्रांसफर कराने पर क्या नया केवाईसी करना होगा?",
 "k_jointacc": "संयुक्त खाते में क्या सभी खाताधारकों का केवाईसी होना ज़रूरी है?", "k_kycid": "केवाईसी पहचानकर्ता (KYC Identifier) क्या है?",
 "k_consent": "केवाईसी पहचानकर्ता से खाता खोलने के लिए क्या मेरी सहमति ज़रूरी है?",
 "k_chennai": "मेरी आईडी पर दिल्ली का पता है लेकिन मैं चेन्नई में रहता हूँ, क्या मैं वहाँ खाता खोल सकता हूँ?",
 "d_limit": "बैंक में जमा राशि पर बीमा कितने रुपये तक मिलता है?", "d_banks": "डीआईसीजीसी का जमा बीमा किन बैंकों पर लागू होता है?",
 "d_premium": "जमा बीमा का प्रीमियम कौन भरता है?", "d_compulsory": "क्या कोई बैंक जमा बीमा योजना से बाहर हो सकता है?",
 "d_multibank": "अगर मेरे दो अलग-अलग बैंकों में पैसे जमा हैं तो क्या बीमा अलग-अलग मिलेगा?",
 "d_liq": "बैंक के परिसमापन में जाने पर डीआईसीजीसी जमाकर्ताओं का दावा कितने समय में चुकाता है?",
 "o_fee": "आरबीआई लोकपाल में शिकायत करने पर क्या कोई शुल्क लगता है?", "o_file": "आरबीआई लोकपाल के पास शिकायत कैसे दर्ज करें?",
 "o_wait": "बैंक जवाब न दे तो मैं कितने दिन बाद लोकपाल से शिकायत कर सकता हूँ?", "o_toll": "आरबीआई का टोल-फ्री शिकायत नंबर क्या है?",
 "o_appeal": "लोकपाल के फ़ैसले (अवार्ड) के खिलाफ अपील कितने दिनों में करनी होती है?",
 "c_five": "बैंक ग्राहकों के पाँच बुनियादी अधिकार कौन से हैं?", "cd_types": "कार्ड कितने प्रकार के होते हैं?",
}
HG = {
 "d_banks": "DICGC insurance kaun kaun se banks par lagu hota hai?", "d_limit": "Bank mein jama paise par insurance kitne rupaye tak milta hai?",
 "d_example": "Agar mera principal 4,95,000 aur interest 4,000 hai toh kitna insured hoga?",
 "d_multibank": "Mere do alag banks mein deposit hain, kya dono ka insurance alag milega?",
 "d_list": "Mera bank DICGC se insured hai ya nahi, yeh kaise pata karu?", "d_excl": "Kaun se deposits insurance mein cover nahi hote?",
 "k_docs": "Bank account kholne ke liye kaun se documents chahiye?", "k_small": "Mere paas koi valid ID nahi hai, kya main bank account khol sakta hoon?",
 "k_aadhaar": "Kya KYC ke liye Aadhaar number dena zaroori hai?", "k_each": "Same bank mein har naye account ke liye kya dobara KYC documents dene padte hain?",
 "k_branch": "Account ek branch se dusri branch mein transfer karne par kya naya KYC karna padega?", "k_kycid": "KYC Identifier kya hota hai?",
 "k_vcip": "Video KYC (V-CIP) mein kya aankh jhapakna zaroori hai?", "k_ack": "KYC update karne ke baad kya bank se acknowledgement milta hai?",
 "o_file": "RBI Ombudsman ke paas complaint online kaise karein?", "o_fee": "Ombudsman mein complaint karne ka koi charge lagta hai?",
 "o_wait": "Bank ne complaint ka reply nahi diya toh Ombudsman ke paas kitne din baad ja sakte hain?", "o_comp": "RBI Ombudsman kitne tak compensation de sakta hai?",
 "o_appeal": "Ombudsman ke award ke khilaf appeal kitne din mein karni hoti hai?", "o_toll": "RBI ka toll free complaint helpline number kya hai?",
 "o_email": "Ombudsman ko email se complaint kahan bhejni hai?", "o_cover": "Ombudsman scheme mein kaun si entities cover hoti hain?",
 "c_five": "Bank customers ke paanch basic rights kaun se hain?", "cd_types": "Cards kitne type ke hote hain?",
 "cd_limits": "ATM se cash nikalne ki limit kaun tay karta hai?", "p_unauth": "Bank wale prepaid instrument (PPI) mein unauthorised transaction hone par kya protection milti hai?",
}
UNANSWERABLE = [
 ("en", "Which bank is offering the highest fixed deposit interest rate this month?"), ("en", "Which stock should I buy to get good returns?"),
 ("en", "Will the RBI cut the repo rate at the next policy meeting?"), ("en", "How can I file my income tax return online?"),
 ("en", "What is the price of gold today?"), ("en", "How do I apply for a passport?"),
 ("en", "What is the minimum balance required in an SBI savings account?"),
 ("hi", "इस महीने किस बैंक की एफडी पर सबसे ज़्यादा ब्याज मिल रहा है?"), ("hi", "आज सोने का भाव क्या है?"),
 ("hi", "ईपीएफ का पैसा ऑनलाइन कैसे निकालें?"), ("hi", "पैन कार्ड बनवाने की प्रक्रिया क्या है?"),
 ("hinglish", "Home loan ke liye sabse sasta interest kaun sa bank deta hai?"), ("hinglish", "Kaun sa share kharidna chahiye?"),
 ("hinglish", "Credit score 750 se kam ho toh personal loan milega kya?"), ("hinglish", "ITR file karne ki last date kya hai?"),
]
EN_ONLY = {"d_limit", "d_banks", "d_premium", "d_compulsory", "d_multibank", "d_liq", "o_fee", "o_file", "o_wait", "o_toll", "o_appeal", "c_five", "cd_types"}


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", t)).strip()


def extract(text: str, anchor: str, max_len: int = 450) -> str:
    a = norm(anchor)
    i = text.find(a)
    if i < 0:
        raise ValueError(f"anchor not found: {anchor!r}")
    left = max((m.end() for m in re.finditer(r"[.?!।]\s", text[:i])), default=0)
    m = re.search(r"[.?!।](\s|$)", text[i + len(a) - 1:])
    right = i + len(a) - 1 + m.end() if m else len(text)
    s = text[left:right].strip(" #*•-")
    if len(s) > max_len:  # very long run-on "sentence": window around the anchor
        lo = max(left, i - 150)
        s = text[lo:min(right, i + len(a) + 250)].strip(" #*•-")
    return s


def main() -> None:
    conn = connect()
    ids, texts = {}, {}
    for k, title in DOCS.items():
        r = conn.execute("SELECT id, text FROM documents WHERE title = %s", (title,)).fetchone()
        if not r:
            sys.exit(f"document missing in DB: {title}")
        ids[k], texts[k] = r["id"], norm(r["text"])
    rows = []
    def add(fact: str | None, lang: str, q: str, answerable: bool = True) -> None:
        r = {"id": "", "question": q, "language": lang, "category": "out_of_scope", "answerable": answerable,
             "expected_answer": "NOT_COVERED (the documents do not answer this)", "gold_doc_ids": [], "gold_evidence": [],
             "difficulty": "easy", "verified": False, "drafted_by": "claude (unreviewed draft)"}
        if answerable:
            cat, exp, anchors = FACTS[fact]
            ev, docs = [], []
            for dk, anchor in anchors:
                ev.append(extract(texts[dk], anchor)); docs.append(ids[dk])
            r.update(category=cat, expected_answer=exp, gold_doc_ids=sorted(set(docs)), gold_evidence=ev, fact=fact)
            r["difficulty"] = "medium" if lang != "en" else ("easy" if len(anchors) > 1 or fact.startswith(("k_", "o_")) else "medium")
            if lang == "hi" and fact in EN_ONLY:
                r["difficulty"] = "hard"  # Hindi question, English-only source: cross-language retrieval
        rows.append(r)
    for k in EN:
        add(k, "en", EN[k])
    for k, q in HI.items():
        add(k, "hi", q)
    for k, q in HG.items():
        add(k, "hinglish", q)
    for lang, q in UNANSWERABLE:
        add(None, lang, q, answerable=False)
    # stratified dev/test split (1/3 dev) by (language, answerable), fixed seed
    rng = random.Random(42)
    groups: dict[tuple, list] = {}
    for r in rows:
        groups.setdefault((r["language"], r["answerable"]), []).append(r)
    dev, test = [], []
    for g in groups.values():
        rng.shuffle(g)
        n_dev = round(len(g) / 3)
        dev += g[:n_dev]; test += g[n_dev:]
    for name, part in (("dev", dev), ("test", test)):
        part.sort(key=lambda r: (r["language"], r["category"], r["question"]))
        for n, r in enumerate(part, 1):
            r["id"] = f"{name[0]}{n:03d}"
        (OUT / f"golden_v1_{name}.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in part) + "\n")
    print(f"dev={len(dev)} test={len(test)} total={len(rows)}")
    # human review sheet
    titles = {ids[k]: DOCS[k] for k in DOCS}
    out = ["# Review sheet — golden_v1 DRAFTS (all unverified)\n",
           "Check each item: (1) question is natural, (2) evidence sentence really answers it, (3) expected answer is right.",
           "Then run: `python eval/mark_verified.py` (verifies every row you did not list as rejected).\n"]
    for name, part in (("DEV", dev), ("TEST", test)):
        out.append(f"\n## {name} ({len(part)})\n")
        for r in part:
            out.append(f"### {r['id']} · {r['language']} · {r['category']} · {r['difficulty']}\n**Q:** {r['question']}  \n**Expected:** {r['expected_answer']}  ")
            for e, d in zip(r["gold_evidence"], r.get("gold_doc_ids", []) * 2):
                out.append(f"**Evidence:** > {e}  ")
            if r["gold_doc_ids"]:
                out.append("**Source:** " + "; ".join(titles.get(d, str(d)) for d in r["gold_doc_ids"]))
            out.append("")
    (OUT / "REVIEW.md").write_text("\n".join(out))


if __name__ == "__main__":
    main()
