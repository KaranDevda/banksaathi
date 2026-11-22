# Review sheet — golden_v1 DRAFTS (all unverified)

Check each item: (1) question is natural, (2) evidence sentence really answers it, (3) expected answer is right.
Then run: `python eval/mark_verified.py` (verifies every row you did not list as rejected).


## DEV (40)

### d001 · en · deposit_insurance · medium
**Q:** Are all my funds held in the same type of ownership at one bank added together for insurance?  
**Expected:** Yes. Funds held in the same type of ownership at the same bank are added together; different ownership or separate banks are insured separately.  
**Evidence:** > All funds held in the same type of ownership at the same bank are added together before deposit insurance is determined.  
**Source:** DICGC – Deposit Insurance FAQs

### d002 · en · deposit_insurance · medium
**Q:** Can a bank opt out of deposit insurance?  
**Expected:** No. The deposit insurance scheme is compulsory and no bank can withdraw from it.  
**Evidence:** > The deposit insurance scheme is compulsory and no bank can withdraw from it.  
**Source:** DICGC – Deposit Insurance FAQs

### d003 · en · deposit_insurance · medium
**Q:** Can the bank adjust my loan dues against my deposit before insurance is paid?  
**Expected:** Yes. Banks can set off their dues from deposits, and insurance is available after netting such dues.  
**Evidence:** > Banks have the right to set off their dues from the amount of deposits as on cut off date.  
**Source:** DICGC – Deposit Insurance FAQs

### d004 · en · deposit_insurance · medium
**Q:** Is a deposit in my sole proprietorship's name added to my personal deposit for the insurance limit?  
**Expected:** Yes. The proprietary-concern deposit and the individual deposit are aggregated, up to Rs 5 lakh.  
**Evidence:** > It is further clarified that the deposit held in the name of the proprietary concern where a depositor is the sole proprietor and the amount of Deposit held in his individual capacity are aggregated and insurance cover is available up to Rupees Five Lakhs in maximum.  
**Source:** DICGC – Deposit Insurance FAQs

### d005 · en · deposit_insurance · medium
**Q:** What kinds of deposits does DICGC insure?  
**Expected:** All deposits such as savings, fixed, current and recurring deposits, except some excluded types.  
**Evidence:** > The DICGC insures all deposits such as savings, fixed, current, recurring, etc.  
**Source:** DICGC – Deposit Insurance FAQs

### d006 · en · deposit_insurance · medium
**Q:** Who pays the deposit insurance premium, the bank or the depositor?  
**Expected:** The insured bank pays the premium entirely; it is not charged to depositors.  
**Evidence:** > Deposit insurance premium is borne entirely by the insured bank.  
**Source:** DICGC – Deposit Insurance FAQs

### d007 · en · kyc · easy
**Q:** Do I need fresh KYC if I transfer my account to another branch of the same bank?  
**Expected:** No. KYC done by one branch remains valid for transfer to another branch of the same bank.  
**Evidence:** > KYC verification once done by one branch/ office of the RE shall be valid for transfer of the account to any other branch/ office of the same RE, provided full KYC verification has already been done for the concerned account and the same is not due for periodic updation.  
**Evidence:** > जब कोई ग्राहक अपना मौजूदा खाता आरई की किसी एक शाखा/कार्यालय से दूसरी शाखा/कार्यालय में स्थानांतरित करता है तो क्या नए सिरे से केवाईसी की आवश्यकता है?** **उत्तर.** आरई की किसी शाखा/कार्यालय द्वारा एक बार किया गया केवाईसी सत्यापन, उसी आरई की किसी अन्य शाखा/कार्यालय में खाते के स्थानांतरण के लिए मान्य होगा, बशर्ते कि संबंधित खाते का पूर्ण केवाईसी सत्यापन किया गया हो और उसमें आवधिक अद्यतनीकरण की आवश्यकता न हो।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### d008 · en · kyc · easy
**Q:** Does the bank need my consent to open an account using my KYC Identifier?  
**Expected:** Yes, the bank must obtain the customer's explicit consent to use the KYC Identifier.  
**Evidence:** > Yes, the RE is required to obtain customer’s explicit consent to use his/ her KYC Identifier for downloading KYC records from CKYCR for the purposes mentioned in reply to Q.  
**Evidence:** > क्या केवाईसी पहचानकर्ता का उपयोग करके खाता खोलने के लिए ग्राहकों की सहमति आवश्यक है?** **उत्तर.** हां, प्रश्न 14 और 15 के उत्तर में उल्लिखित उद्देश्यों के लिए सीकेवाईसीआर से केवाईसी रिकॉर्ड डाउनलोड करने के लिए ग्राहक के केवाईसी पहचानकर्ता का उपयोग करने के लिए आरई को ग्राहक की स्पष्ट सहमति प्राप्त करना आवश्यक है।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### d009 · en · kyc · easy
**Q:** Is Aadhaar number mandatory for KYC?  
**Expected:** No, Aadhaar is not mandatory for KYC, except where the customer wants to receive benefits or subsidies under notified schemes.  
**Evidence:** > However, in case the customer is desirous of receiving any benefit or subsidy under any scheme notified under section 7 of the Aadhaar (Targeted Delivery of Financial and Other subsidies, Benefits and Services) Act, 2016 (18 of 2016), the customer shall provide the Aadhaar number.  
**Evidence:** > क्या केवाईसी के लिए आधार संख्या अनिवार्य है** **उत्तर.** नहीं। तथापि, यदि ग्राहक आधार (वित्तीय और अन्य सहायिकियों, प्रसुविधाओं और सेवाओं का लक्ष्यित परिदान) अधिनियम, 2016 (2016 का 18) की धारा 7 के तहत अधिसूचित किसी भी योजना का कोई लाभ अथवा सब्सिडी प्राप्त करना चाहता है, तो ग्राहक को आधार संख्या प्रदान करनी होगी।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### d010 · en · kyc · easy
**Q:** Is KYC required for all holders of a joint account?  
**Expected:** Yes. All account holders of a joint account must submit the KYC documents.  
**Evidence:** > Yes, documents as mentioned in reply to Q 5 above shall be submitted by all account holders of a joint account to the RE.  
**Evidence:** > क्या संयुक्त खाते के सभी खाताधारकों का केवाईसी करना आवश्यक है?** **उत्तर.** हाँ, उपरोक्त प्रश्न 5 के उत्तर में उल्लिखित दस्तावेज संयुक्त खाते के सभी खाताधारकों द्वारा आरई को प्रस्तुत किए जाएंगे।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### d011 · en · kyc · easy
**Q:** My name changed and my ID does not show the new name. How can I open an account?  
**Expected:** Submit the OVD with the earlier name along with the Gazette notification or marriage certificate showing the name change.  
**Evidence:** > In such case, an OVD containing the earlier name along with a copy of the Gazette notification, or marriage certificate issued by the State Government, as applicable, indicating the change in name, can be submitted for opening the account.  
**Evidence:** > यदि नाम में परिवर्तन हुआ है और ओवीडी में नया नाम शामिल नहीं है, तो कोई खाता कैसे खोल सकता है?** **उत्तर.** ऐसे मामले में, खाता खोलने के लिए पूर्ववर्ती नाम का एक ओवीडी के साथ राजपत्र अधिसूचना की एक प्रति, अथवा राज्य सरकार द्वारा जारी विवाह प्रमाण पत्र, जैसा भी लागू हो, नाम में परिवर्तन का उल्लेख करते हुए प्रस्तुत किया जा सकता है।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### d012 · en · kyc · easy
**Q:** What is KYC?  
**Expected:** KYC is a process by which a bank obtains and verifies a customer's identity, address, nature of business and financial status.  
**Evidence:** > KYC is a process by which a Regulated Entity (RE), including a bank, obtains information on identity and address of the customer, nature of business and financial status of a customer and, verifies the same.  
**Evidence:** > अपने ग्राहक को जानिए (केवाईसी) क्या है?** **उत्तर.** केवाईसी एक ऐसी प्रक्रिया है जिसके द्वारा एक विनियमित संस्था (आरई), जिसमें बैंक भी शामिल है, ग्राहक की पहचान और पता, व्यवसाय की प्रकृति और वित्तीय स्थिति के बारे में जानकारी प्राप्त करती हैं और उसका सत्यापन करती है।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### d013 · en · kyc · easy
**Q:** Who is a walk-in customer?  
**Expected:** A person who has no account-based relationship with the bank but does transactions with it.  
**Evidence:** > A “Walk-in Customer” means a person who does not have an account-based relationship with the RE, but undertakes transactions with the RE.  
**Evidence:** > वाक-इन ग्राहक कौन है?** **उत्तर.** "वाक-इन ग्राहक" का अर्थ ऐसे व्यक्ति से है जिसका आरई के साथ खाता-आधारित संबंध नहीं है, लेकिन वह आरई के साथ लेन-देन करता है।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### d014 · en · ombudsman · easy
**Q:** Do I have to pay any fee to file a complaint with the RBI Ombudsman?  
**Expected:** No. There is no charge or fee for filing or resolving complaints.  
**Evidence:** > There is no charge or fee for filing or resolving complaints under RB-IOS, 2026.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### d015 · en · ombudsman · easy
**Q:** From which date does the RBI Integrated Ombudsman Scheme 2026 come into force?  
**Expected:** It comes into force from July 1, 2026.  
**Evidence:** > It comes into force with effect from July 1, 2026.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### d016 · en · ombudsman · easy
**Q:** What is the toll-free number of the RBI contact centre?  
**Expected:** Toll free number 14448 (IVRS available 24x7).  
**Evidence:** > The IVRS facility on Toll Free No. 14448 is available 24x7.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### d017 · en · ombudsman · easy
**Q:** Which regulated entities are covered under the Ombudsman scheme?  
**Expected:** Banks, certain NBFCs, non-bank Prepaid Payment Instrument issuers and Credit Information Companies.  
**Evidence:** > The major categories covered are banks, certain NBFCs, non-bank Prepaid Payment Instrument issuers, and Credit Information Companies.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### d018 · en · ombudsman · easy
**Q:** Within how many days can I appeal against an Ombudsman Award?  
**Expected:** Within 30 days from the date of receipt of the Award.  
**Evidence:** > A complainant who is aggrieved by an Award may file an appeal before the Appellate Authority within 30 days from the date of receipt of the Award.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### d019 · en · out_of_scope · easy
**Q:** How can I file my income tax return online?  
**Expected:** NOT_COVERED (the documents do not answer this)  

### d020 · en · out_of_scope · easy
**Q:** Which bank is offering the highest fixed deposit interest rate this month?  
**Expected:** NOT_COVERED (the documents do not answer this)  

### d021 · hi · deposit_insurance · hard
**Q:** क्या कोई बैंक जमा बीमा योजना से बाहर हो सकता है?  
**Expected:** No. The deposit insurance scheme is compulsory and no bank can withdraw from it.  
**Evidence:** > The deposit insurance scheme is compulsory and no bank can withdraw from it.  
**Source:** DICGC – Deposit Insurance FAQs

### d022 · hi · deposit_insurance · hard
**Q:** जमा बीमा का प्रीमियम कौन भरता है?  
**Expected:** The insured bank pays the premium entirely; it is not charged to depositors.  
**Evidence:** > Deposit insurance premium is borne entirely by the insured bank.  
**Source:** DICGC – Deposit Insurance FAQs

### d023 · hi · kyc · medium
**Q:** अगर मेरे पास कोई मान्य पहचान दस्तावेज़ नहीं है तो क्या मैं बैंक खाता खोल सकता हूँ?  
**Expected:** Yes, the customer can open a 'Small Account' by giving a self-attested photograph and other prescribed details.  
**Evidence:** > In case a customer does not possess an OVD, he can still open a ‘Small Account’ with a bank.  
**Evidence:** > 'लघु खाता' क्या है?** **उत्तर.** यदि किसी ग्राहक के पास ओवीडी नहीं है, तब भी वह बैंक में 'लघु खाता' खोल सकता है।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### d024 · hi · kyc · medium
**Q:** केवाईसी (अपने ग्राहक को जानिए) क्या होता है?  
**Expected:** KYC is a process by which a bank obtains and verifies a customer's identity, address, nature of business and financial status.  
**Evidence:** > KYC is a process by which a Regulated Entity (RE), including a bank, obtains information on identity and address of the customer, nature of business and financial status of a customer and, verifies the same.  
**Evidence:** > अपने ग्राहक को जानिए (केवाईसी) क्या है?** **उत्तर.** केवाईसी एक ऐसी प्रक्रिया है जिसके द्वारा एक विनियमित संस्था (आरई), जिसमें बैंक भी शामिल है, ग्राहक की पहचान और पता, व्यवसाय की प्रकृति और वित्तीय स्थिति के बारे में जानकारी प्राप्त करती हैं और उसका सत्यापन करती है।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### d025 · hi · kyc · medium
**Q:** केवाईसी पहचानकर्ता (KYC Identifier) क्या है?  
**Expected:** A unique number or code assigned to a customer by the Central KYC Records Registry (CKYCR).  
**Evidence:** > KYC Identifier means the unique number or code assigned to a customer of an RE by the Central KYC Records Registry (CKYCR).  
**Evidence:** > यह ग्राहक के लिए कैसे उपयोगी है?** **उत्तर.** केवाईसी पहचानकर्ता का अर्थ है केंद्रीय केवाईसी रिकॉर्ड रजिस्ट्री (सीकेवाईसीआर) द्वारा आरई के ग्राहक को सौंपा गया एकमात्र नंबर अथवा कोड।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### d026 · hi · kyc · medium
**Q:** खाता एक शाखा से दूसरी शाखा में ट्रांसफर कराने पर क्या नया केवाईसी करना होगा?  
**Expected:** No. KYC done by one branch remains valid for transfer to another branch of the same bank.  
**Evidence:** > KYC verification once done by one branch/ office of the RE shall be valid for transfer of the account to any other branch/ office of the same RE, provided full KYC verification has already been done for the concerned account and the same is not due for periodic updation.  
**Evidence:** > जब कोई ग्राहक अपना मौजूदा खाता आरई की किसी एक शाखा/कार्यालय से दूसरी शाखा/कार्यालय में स्थानांतरित करता है तो क्या नए सिरे से केवाईसी की आवश्यकता है?** **उत्तर.** आरई की किसी शाखा/कार्यालय द्वारा एक बार किया गया केवाईसी सत्यापन, उसी आरई की किसी अन्य शाखा/कार्यालय में खाते के स्थानांतरण के लिए मान्य होगा, बशर्ते कि संबंधित खाते का पूर्ण केवाईसी सत्यापन किया गया हो और उसमें आवधिक अद्यतनीकरण की आवश्यकता न हो।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### d027 · hi · kyc · medium
**Q:** मेरी आईडी पर दिल्ली का पता है लेकिन मैं चेन्नई में रहता हूँ, क्या मैं वहाँ खाता खोल सकता हूँ?  
**Expected:** Yes, by submitting a 'deemed to be OVD' as proof of current address, then updating the OVD within the prescribed time.  
**Evidence:** > The customer can open an account with a RE by submitting a *deemed to be OVD* for the purpose of proof of address.  
**Evidence:** > मान लीजिए यदि कोई ग्राहक चेन्नै में रह रहा है, लेकिन उसके ओवीडी में नई दिल्ली का पता है, तो क्या वह चेन्नै में खाता खोल सकता है?** **उत्तर.** हाँ, ग्राहक, पते के प्रमाण के लिए *मान्य ओवीडी* जमा कर आरई में खाता खोल सकता है।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### d028 · hi · ombudsman · hard
**Q:** बैंक जवाब न दे तो मैं कितने दिन बाद लोकपाल से शिकायत कर सकता हूँ?  
**Expected:** If the entity has not replied within 30 days (or the time set by RBI/NPCI/card network guidelines, whichever is higher), or you are dissatisfied with the reply.  
**Evidence:** > A complaint can be filed before the RBI Ombudsman if the complainant has not received any reply within 30 days or within the time specified by RBI, NPCI or Card Network guidelines, if any, whichever is higher, after the Regulated Entity received the complaint; or if the complainant is not satisfied with the reply/resolution provided by the Regulated Entity.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### d029 · hi · ombudsman · hard
**Q:** लोकपाल के फ़ैसले (अवार्ड) के खिलाफ अपील कितने दिनों में करनी होती है?  
**Expected:** Within 30 days from the date of receipt of the Award.  
**Evidence:** > A complainant who is aggrieved by an Award may file an appeal before the Appellate Authority within 30 days from the date of receipt of the Award.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### d030 · hi · out_of_scope · easy
**Q:** इस महीने किस बैंक की एफडी पर सबसे ज़्यादा ब्याज मिल रहा है?  
**Expected:** NOT_COVERED (the documents do not answer this)  

### d031 · hinglish · deposit_insurance · medium
**Q:** Bank mein jama paise par insurance kitne rupaye tak milta hai?  
**Expected:** Up to Rs 5,00,000 (5 lakh) per depositor per bank, for principal and interest together.  
**Evidence:** > eposit received outside India Any amount, which has been specifically exempted by the corporation with the previous approval of Reserve Bank of India Each depositor in a bank is insured upto a maximum of ₹ 5,00,000 (Rupees Five Lakhs) for both principal and interest amount held by him in the same right and same capacity as on the date of liquidation/cancellation of bank's license or the date on which the scheme of amalgamation/merger/reconstruction  
**Evidence:** > Presently, each depositor in a bank is insured upto a maximum of ₹ 5,00,000 /- (Rupees Five Lakhs only) for both principal and interest amount held by him/her in the “same right and same capacity” as on · the date of liquidation/cancellation of a bank's licence or the date on which the scheme of amalgamation/merg  
**Source:** DICGC – Deposit Insurance FAQs; DICGC – Information Leaflet 2024-25

### d032 · hinglish · deposit_insurance · medium
**Q:** DICGC insurance kaun kaun se banks par lagu hota hai?  
**Expected:** All commercial banks (including foreign bank branches, local area banks, RRBs) and all co-operative banks are insured by DICGC.  
**Evidence:** > FAQs Commercial Banks : All commercial banks including branches of foreign banks functioning in India, local area banks and regional rural banks are insured by the DICGC.  
**Source:** DICGC – Deposit Insurance FAQs

### d033 · hinglish · kyc · medium
**Q:** KYC update karne ke baad kya bank se acknowledgement milta hai?  
**Expected:** Yes. The bank shall give an acknowledgement after receiving updated KYC information or self-declaration.  
**Evidence:** > Yes, once a customer submits updated KYC information or self-declaration to the RE, it shall provide an acknowledgement to this effect to the customer.  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025)

### d034 · hinglish · kyc · medium
**Q:** Same bank mein har naye account ke liye kya dobara KYC documents dene padte hain?  
**Expected:** No. An existing KYC-compliant customer need not resubmit KYC documents for another account with the same bank.  
**Evidence:** > No, if an existing KYC compliant customer of an RE desires to open another account or avail any other product/ service from the same RE, he is not required to submit any KYC document unless there is a change in the information with respect to his identity and/ or address.  
**Evidence:** > क्या ग्राहक को उसी आरई के साथ खोले गए प्रत्येक खाते के लिए केवाईसी दस्तावेज़ प्रस्तुत करने होंगे?** **उत्तर.** नहीं, यदि किसी आरई का कोई मौजूदा केवाईसी अनुपालक ग्राहक उसी आरई में दूसरा खाता खोलना चाहता है अथवा कोई अन्य उत्पाद/सेवा प्राप्त करना चाहता है, तो उसे कोई केवाईसी दस्तावेज़ जमा करने की आवश्यकता नहीं है, जब तक कि उसकी पहचान और/अथवा पते से संबंधित जानकारी में कोई बदलाव न हो।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### d035 · hinglish · kyc · medium
**Q:** Video KYC (V-CIP) mein kya aankh jhapakna zaroori hai?  
**Expected:** V-CIP is an alternate customer identification method using video and facial recognition.  
**Evidence:** > V-CIP is an alternate method of customer identification with facial recognition and customer due diligence that allows REs to obtain and verify a customer’s identity information through a digital, secure, live, informed and consent-based and live audio-visual interaction between an authorised RE official and the customer to obtain identification information required for CDD purpose.  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025)

### d036 · hinglish · ombudsman · medium
**Q:** Bank ne complaint ka reply nahi diya toh Ombudsman ke paas kitne din baad ja sakte hain?  
**Expected:** If the entity has not replied within 30 days (or the time set by RBI/NPCI/card network guidelines, whichever is higher), or you are dissatisfied with the reply.  
**Evidence:** > A complaint can be filed before the RBI Ombudsman if the complainant has not received any reply within 30 days or within the time specified by RBI, NPCI or Card Network guidelines, if any, whichever is higher, after the Regulated Entity received the complaint; or if the complainant is not satisfied with the reply/resolution provided by the Regulated Entity.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### d037 · hinglish · ombudsman · medium
**Q:** Ombudsman ke award ke khilaf appeal kitne din mein karni hoti hai?  
**Expected:** Within 30 days from the date of receipt of the Award.  
**Evidence:** > A complainant who is aggrieved by an Award may file an appeal before the Appellate Authority within 30 days from the date of receipt of the Award.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### d038 · hinglish · ombudsman · medium
**Q:** Ombudsman mein complaint karne ka koi charge lagta hai?  
**Expected:** No. There is no charge or fee for filing or resolving complaints.  
**Evidence:** > There is no charge or fee for filing or resolving complaints under RB-IOS, 2026.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### d039 · hinglish · out_of_scope · easy
**Q:** Credit score 750 se kam ho toh personal loan milega kya?  
**Expected:** NOT_COVERED (the documents do not answer this)  

### d040 · hinglish · prepaid_payments · medium
**Q:** Bank wale prepaid instrument (PPI) mein unauthorised transaction hone par kya protection milti hai?  
**Expected:** Bank PPI issuers follow RBI circulars on limiting customer liability in unauthorised electronic banking transactions.  
**Evidence:** > Bank PPI issuers shall be guided by RBI circulars DBR.No.Leg.BC.78/09.07.005/2017-18 dated July 6, 2017 or DCBR.BPD.(PCB/RCB).Cir.No.06/12.05.001/2017-18 dated December 14, 2017, as applicable on Customer Protection – Limiting Liability of Customers in Unauthorised Electronic Banking Transactions.  
**Source:** RBI – FAQs on Prepaid Payment Instruments (PPIs)


## TEST (81)

### t001 · en · cards · medium
**Q:** What are the different types of cards?  
**Expected:** Three types: debit, credit and prepaid cards.  
**Evidence:** > There are three types of cards (a) debit, (b) credit, and (c) prepaid.  
**Source:** RBI – FAQs on Card Transactions

### t002 · en · cards · medium
**Q:** Who decides the ATM cash withdrawal limit on a card?  
**Expected:** The card issuer decides the limits for ATM cash withdrawal and purchases; the cardholder can set limits within them.  
**Evidence:** > Ans: The limits on cash withdrawal at ATMs and for purchase of goods and services are decided by the card issuer.  
**Source:** RBI – FAQs on Card Transactions

### t003 · en · customer_rights · medium
**Q:** What are the five basic rights in the RBI Charter of Customer Rights?  
**Expected:** Fair treatment; transparency, fair and honest dealing; suitability; privacy; grievance redress and compensation.  
**Evidence:** > These are: (i) Right to Fair Treatment; (ii) Right to Transparency; Fair and Honest Dealing; (iii) Right to Suitability; (iv) Right to Privacy; and (v) Right to Grievance Redress and Compensation.  
**Source:** RBI – Charter of Customer Rights (press release)

### t004 · en · deposit_insurance · medium
**Q:** Are co-operative banks covered under deposit insurance?  
**Expected:** Yes, at present all co-operative banks are covered by DICGC.  
**Evidence:** > At present all co-operative banks are covered by the DICGC.  
**Source:** DICGC – Deposit Insurance FAQs

### t005 · en · deposit_insurance · medium
**Q:** Are joint accounts with the names in a different order insured separately?  
**Expected:** Yes. Joint accounts where the names are in a different order or the persons differ are treated as different capacity, each insured separately up to Rs 5 lakh.  
**Evidence:** > then, the deposits held in these joint accounts are considered as held in the different capacity and different right.  
**Source:** DICGC – Deposit Insurance FAQs

### t006 · en · deposit_insurance · medium
**Q:** Are primary co-operative societies insured by DICGC?  
**Expected:** No, primary cooperative societies are not insured by DICGC.  
**Evidence:** > Primary cooperative societies are not insured by the DICGC.  
**Source:** DICGC – Deposit Insurance FAQs

### t007 · en · deposit_insurance · medium
**Q:** How do I find out whether my bank is insured by DICGC?  
**Expected:** The list of insured banks is published on the DICGC website.  
**Evidence:** > The list of insured banks is published on the DICGC website on the home page as well as under the ‘For Depositors’ Tab.  
**Source:** DICGC – Information Leaflet 2024-25

### t008 · en · deposit_insurance · medium
**Q:** How long does DICGC take to pay the claim amount when a bank goes into liquidation?  
**Expected:** DICGC pays the liquidator the claim amount (up to Rs 5 lakh per depositor) within two months of receiving the claim list.  
**Evidence:** > If a bank goes into liquidation, DICGC is liable to pay to the liquidator the claim amount of each depositor up to Rupees five lakhs within two months from the date of receipt of claim list from the liquidator.  
**Source:** DICGC – Deposit Insurance FAQs

### t009 · en · deposit_insurance · medium
**Q:** How many days does a bank under All-Inclusive Directions have to submit the list of depositors?  
**Expected:** Within 45 days from the date of imposition of AID.  
**Evidence:** > In terms of Section 18A (2) of the DICGC Act, 1961, insured banks placed under AID are mandated to furnish, in the format prescribed by DICGC, a list showing the outstanding deposits of each depositor as on the date of imposition of AID within 45 days from the date of imposition of AID.  
**Source:** DICGC – Deposit Insurance FAQs

### t010 · en · deposit_insurance · medium
**Q:** I have deposits in two different banks. Is each one insured separately?  
**Expected:** Yes. The insurance limit is applied separately to the deposits in each bank.  
**Evidence:** > If you have deposits with more than one bank, deposit insurance coverage limit is applied separately to the deposits in each bank.  
**Source:** DICGC – Deposit Insurance FAQs

### t011 · en · deposit_insurance · medium
**Q:** If I have accounts in different branches of the same bank, is the insurance limit counted per branch?  
**Expected:** No. Deposits in different branches of the same bank are aggregated and the maximum cover is Rs 5 lakh.  
**Evidence:** > The deposits kept in different branches of a bank are aggregated for the purpose of insurance cover and a maximum amount of upto Rupees five lakhs is paid.  
**Source:** DICGC – Deposit Insurance FAQs

### t012 · en · deposit_insurance · medium
**Q:** If my principal is Rs 4,95,000 and the interest is Rs 4,000, how much is insured?  
**Expected:** Rs 4,99,000 would be insured (principal plus accrued interest, within the Rs 5 lakh limit).  
**Evidence:** > For example, if an individual had an account with a principal amount of ₹ 4,95,000 plus accrued interest of ₹ 4,000, the total amount insured by the DICGC would be ₹4,99,000.  
**Source:** DICGC – Deposit Insurance FAQs

### t013 · en · deposit_insurance · medium
**Q:** What form must depositors submit to claim insurance money from a bank under All-Inclusive Directions?  
**Expected:** The duly signed willingness form, with attested copies of officially valid documents.  
**Evidence:** > Depositors are required to approach the CEO / administrator of such bank, as the case may be, and furnish the duly signed willingness form (available with the bank) accompanied by duly attested copies of officially valid documents (OVDs) ascertaining the identity of the depositor.  
**Source:** DICGC – Deposit Insurance FAQs

### t014 · en · deposit_insurance · medium
**Q:** What is the email address to complain to DICGC?  
**Expected:** Email dicgc.complaints@rbi.org.in.  
**Evidence:** > In case you want to report a complaint, please email us at dicgc.complaints@rbi.org.in Premium payable by a bank is determined on the basis of its total deposits as on the last day of the preceding half year.  
**Source:** DICGC – Deposit Insurance FAQs

### t015 · en · deposit_insurance · easy
**Q:** What is the maximum amount insured per depositor in a bank?  
**Expected:** Up to Rs 5,00,000 (5 lakh) per depositor per bank, for principal and interest together.  
**Evidence:** > eposit received outside India Any amount, which has been specifically exempted by the corporation with the previous approval of Reserve Bank of India Each depositor in a bank is insured upto a maximum of ₹ 5,00,000 (Rupees Five Lakhs) for both principal and interest amount held by him in the same right and same capacity as on the date of liquidation/cancellation of bank's license or the date on which the scheme of amalgamation/merger/reconstruction  
**Evidence:** > Presently, each depositor in a bank is insured upto a maximum of ₹ 5,00,000 /- (Rupees Five Lakhs only) for both principal and interest amount held by him/her in the “same right and same capacity” as on · the date of liquidation/cancellation of a bank's licence or the date on which the scheme of amalgamation/merg  
**Source:** DICGC – Deposit Insurance FAQs; DICGC – Information Leaflet 2024-25

### t016 · en · deposit_insurance · medium
**Q:** Which banks are covered by DICGC deposit insurance?  
**Expected:** All commercial banks (including foreign bank branches, local area banks, RRBs) and all co-operative banks are insured by DICGC.  
**Evidence:** > FAQs Commercial Banks : All commercial banks including branches of foreign banks functioning in India, local area banks and regional rural banks are insured by the DICGC.  
**Source:** DICGC – Deposit Insurance FAQs

### t017 · en · deposit_insurance · medium
**Q:** Which deposits are not covered by deposit insurance?  
**Expected:** Deposits of foreign and Central/State governments, inter-bank deposits and amounts due on deposits received outside India are not insured.  
**Evidence:** > deposits except the following types of deposits Deposits of foreign Governments; Deposits of Central/State Governments; Inter-bank deposits; Any amount due on account of any deposit received outside India Any amount, which has been specifically exempted by the corporation with the previous approval of Reserve Bank of India Each depositor in a bank is insured upto a  
**Source:** DICGC – Deposit Insurance FAQs

### t018 · en · deposit_insurance · medium
**Q:** Within how many days must DICGC settle claims when a bank is placed under All-Inclusive Directions?  
**Expected:** Within 90 days, if the bank submits the depositor list within 45 days of the directions.  
**Evidence:** > In terms of Section 18A (with effect from September 01, 2021) read with Section 16 of the DICGC Act, 1961, the Corporation is liable to settle deposit insurance claims of insured banks placed under All-Inclusive Directions (AID) within 90 days, subject to submission of a list showing outstanding deposits of each depositor by the insured bank within the statutory timeline of 45 days of imposition of AID by RBI.  
**Source:** DICGC – Deposit Insurance FAQs

### t019 · en · kyc · easy
**Q:** Do I get an acknowledgement after submitting documents for KYC updation?  
**Expected:** Yes. The bank shall give an acknowledgement after receiving updated KYC information or self-declaration.  
**Evidence:** > Yes, once a customer submits updated KYC information or self-declaration to the RE, it shall provide an acknowledgement to this effect to the customer.  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025)

### t020 · en · kyc · easy
**Q:** Do I have to submit KYC documents again for each new account with the same bank?  
**Expected:** No. An existing KYC-compliant customer need not resubmit KYC documents for another account with the same bank.  
**Evidence:** > No, if an existing KYC compliant customer of an RE desires to open another account or avail any other product/ service from the same RE, he is not required to submit any KYC document unless there is a change in the information with respect to his identity and/ or address.  
**Evidence:** > क्या ग्राहक को उसी आरई के साथ खोले गए प्रत्येक खाते के लिए केवाईसी दस्तावेज़ प्रस्तुत करने होंगे?** **उत्तर.** नहीं, यदि किसी आरई का कोई मौजूदा केवाईसी अनुपालक ग्राहक उसी आरई में दूसरा खाता खोलना चाहता है अथवा कोई अन्य उत्पाद/सेवा प्राप्त करना चाहता है, तो उसे कोई केवाईसी दस्तावेज़ जमा करने की आवश्यकता नहीं है, जब तक कि उसकी पहचान और/अथवा पते से संबंधित जानकारी में कोई बदलाव न हो।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t021 · en · kyc · easy
**Q:** I don't have any officially valid document. Can I still open a bank account?  
**Expected:** Yes, the customer can open a 'Small Account' by giving a self-attested photograph and other prescribed details.  
**Evidence:** > In case a customer does not possess an OVD, he can still open a ‘Small Account’ with a bank.  
**Evidence:** > 'लघु खाता' क्या है?** **उत्तर.** यदि किसी ग्राहक के पास ओवीडी नहीं है, तब भी वह बैंक में 'लघु खाता' खोल सकता है।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t022 · en · kyc · easy
**Q:** Is KYC mandatory?  
**Expected:** Yes, KYC is mandatory when starting an account-based relationship and in other specified situations.  
**Evidence:** > Yes, KYC is mandatorily required to be carried out: at the time of commencement of an account-based relationship, i.e., opening any type of account with the RE; or when a walk-in-customer carries out occasional transaction of an amount equal to or exceeding ₹50,000 (whether conducted as a single tra  
**Evidence:** > एक विनियमित संस्था को केवाईसी कब करना आवश्यक है?** **उत्तर.** हाँ, केवाईसी अनिवार्य रूप से किया जाना है: (ए) खाता-आधारित संबंध की शुरुआत करते समय अर्थात विनियमित संस्था के साथ किसी भी प्रकार का खाता खोलते समय; अथवा (बी) जब कोई वॉक इन ग्राहक ₹50,000 के बराबर अथवा उससे अधिक राशि का कभी-कभार लेन-देन करता है (चाहे वह एकल लेन-देन हो अथवा कई लेन-देन जो आपस  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t023 · en · kyc · easy
**Q:** Is blinking or making facial gestures mandatory during video KYC?  
**Expected:** No. Specific gestures like blinking, smiling or frowning are not mandatory for the liveness check.  
**Evidence:** > are not mandatory for liveness check.  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025)

### t024 · en · kyc · easy
**Q:** My ID has a Delhi address but I live in Chennai. Can I open an account in Chennai?  
**Expected:** Yes, by submitting a 'deemed to be OVD' as proof of current address, then updating the OVD within the prescribed time.  
**Evidence:** > The customer can open an account with a RE by submitting a *deemed to be OVD* for the purpose of proof of address.  
**Evidence:** > मान लीजिए यदि कोई ग्राहक चेन्नै में रह रहा है, लेकिन उसके ओवीडी में नई दिल्ली का पता है, तो क्या वह चेन्नै में खाता खोल सकता है?** **उत्तर.** हाँ, ग्राहक, पते के प्रमाण के लिए *मान्य ओवीडी* जमा कर आरई में खाता खोल सकता है।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t025 · en · kyc · easy
**Q:** What documents are required to open a bank account as an individual?  
**Expected:** An officially valid document (OVD) or equivalent e-document for identity/address, plus the other documents listed (such as PAN/Form 60, photograph).  
**Evidence:** > Following documents are required for opening of an account by an individual: (a) any one of the following Officially Valid Documents (OVDs) or the equivalent e-document thereof, containing details of his name and address, viz., the passport, the driving licence, proof of possession of Aadhaar number, the Voter's Identity Ca  
**Evidence:** > किसी व्यक्ति द्वारा बैंक खाता खोलने के लिए कौन से दस्तावेज़ आवश्यक हैं?** **उत्तर.** किसी व्यक्ति द्वारा खाता खोलने के लिए निम्नलिखित दस्तावेज़ आवश्यक हैं: (ए) निम्नलिखित आधिकारिक रूप से मान्य दस्तावेज़ों (ओवीडी) में से कोई एक अथवा उसके समतुल्य ई-दस्तावेज़, जिसमें उसके नाम और पते का विवरण हो, जैसे: पासपोर्ट, ड्राइविंग लाइसेंस, आधार संख्या होने का प्रमाण, भारत के निर्वाचन आयोग द्वारा जारी मतदाता पहचान  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t026 · en · kyc · easy
**Q:** What is Video-based Customer Identification Process (V-CIP)?  
**Expected:** V-CIP is an alternate customer identification method using video and facial recognition.  
**Evidence:** > V-CIP is an alternate method of customer identification with facial recognition and customer due diligence that allows REs to obtain and verify a customer’s identity information through a digital, secure, live, informed and consent-based and live audio-visual interaction between an authorised RE official and the customer to obtain identification information required for CDD purpose.  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025)

### t027 · en · kyc · easy
**Q:** What is a KYC Identifier?  
**Expected:** A unique number or code assigned to a customer by the Central KYC Records Registry (CKYCR).  
**Evidence:** > KYC Identifier means the unique number or code assigned to a customer of an RE by the Central KYC Records Registry (CKYCR).  
**Evidence:** > यह ग्राहक के लिए कैसे उपयोगी है?** **उत्तर.** केवाईसी पहचानकर्ता का अर्थ है केंद्रीय केवाईसी रिकॉर्ड रजिस्ट्री (सीकेवाईसीआर) द्वारा आरई के ग्राहक को सौंपा गया एकमात्र नंबर अथवा कोड।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t028 · en · kyc · easy
**Q:** Why does my bank ask for KYC documents again when I already submitted them?  
**Expected:** Banks must keep KYC records up to date as part of ongoing due diligence.  
**Evidence:** > RE is required to update the customers’ KYC records as part of ongoing due diligence process to ensure that the information or data collected under CDD is kept up to date and relevant.  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025)

### t029 · en · ombudsman · easy
**Q:** How can I file a complaint with the RBI Ombudsman?  
**Expected:** Online through the CMS portal at https://cms.rbi.org.in, by email to crpc@rbi.org.in, or by post to the CRPC in Chandigarh.  
**Evidence:** > Online: through the CMS portal at https://cms.rbi.org.in.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### t030 · en · ombudsman · easy
**Q:** How long must I wait for my bank to reply before I can approach the RBI Ombudsman?  
**Expected:** If the entity has not replied within 30 days (or the time set by RBI/NPCI/card network guidelines, whichever is higher), or you are dissatisfied with the reply.  
**Evidence:** > A complaint can be filed before the RBI Ombudsman if the complainant has not received any reply within 30 days or within the time specified by RBI, NPCI or Card Network guidelines, if any, whichever is higher, after the Regulated Entity received the complaint; or if the complainant is not satisfied with the reply/resolution provided by the Regulated Entity.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### t031 · en · ombudsman · easy
**Q:** To which email address should I send a complaint under the Ombudsman scheme?  
**Expected:** Send the complaint to crpc@rbi.org.in.  
**Evidence:** > E-mail: by sending the complaint to crpc@rbi.org.in.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### t032 · en · ombudsman · easy
**Q:** What is the RBI Integrated Ombudsman Scheme 2026?  
**Expected:** RB-IOS 2026 is a cost-free, expeditious and non-adversarial grievance redress mechanism for complaints about deficiency in service by regulated entities.  
**Evidence:** > The Reserve Bank - Integrated Ombudsman Scheme, 2026 (RB-IOS, 2026 / the Scheme) is a cost-free, expeditious and non-adversarial alternate grievance redress mechanism for customer complaints involving deficiency in service by Regulated Entities covered under the Scheme.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### t033 · en · ombudsman · easy
**Q:** What is the maximum compensation the RBI Ombudsman can award for consequential loss?  
**Expected:** Up to Rs 30 lakh for consequential loss.  
**Evidence:** > However, for any consequential loss suffered by the complainant, the RBI Ombudsman has the power to provide compensation up to Rs 30 lakh.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### t034 · en · ombudsman · easy
**Q:** What is the postal address of the RBI Centralised Receipt and Processing Centre?  
**Expected:** Centralised Receipt and Processing Centre, Reserve Bank of India, Central Vista, Sector 17, Chandigarh - 160017.  
**Evidence:** > Physical mode: by sending the duly signed complaint form with supporting documents to Centralised Receipt and Processing Centre, Reserve Bank of India, Central Vista, Sector 17, Chandigarh - 160017.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### t035 · en · ombudsman · easy
**Q:** Which earlier scheme does RB-IOS 2026 replace?  
**Expected:** It replaces the Reserve Bank - Integrated Ombudsman Scheme, 2021.  
**Evidence:** > RB-IOS, 2026 replaces the Reserve Bank - Integrated Ombudsman Scheme, 2021.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### t036 · en · out_of_scope · easy
**Q:** How do I apply for a passport?  
**Expected:** NOT_COVERED (the documents do not answer this)  

### t037 · en · out_of_scope · easy
**Q:** What is the minimum balance required in an SBI savings account?  
**Expected:** NOT_COVERED (the documents do not answer this)  

### t038 · en · out_of_scope · easy
**Q:** What is the price of gold today?  
**Expected:** NOT_COVERED (the documents do not answer this)  

### t039 · en · out_of_scope · easy
**Q:** Which stock should I buy to get good returns?  
**Expected:** NOT_COVERED (the documents do not answer this)  

### t040 · en · out_of_scope · easy
**Q:** Will the RBI cut the repo rate at the next policy meeting?  
**Expected:** NOT_COVERED (the documents do not answer this)  

### t041 · en · prepaid_payments · medium
**Q:** What protection do I have for unauthorised transactions on a bank-issued prepaid instrument?  
**Expected:** Bank PPI issuers follow RBI circulars on limiting customer liability in unauthorised electronic banking transactions.  
**Evidence:** > Bank PPI issuers shall be guided by RBI circulars DBR.No.Leg.BC.78/09.07.005/2017-18 dated July 6, 2017 or DCBR.BPD.(PCB/RCB).Cir.No.06/12.05.001/2017-18 dated December 14, 2017, as applicable on Customer Protection – Limiting Liability of Customers in Unauthorised Electronic Banking Transactions.  
**Source:** RBI – FAQs on Prepaid Payment Instruments (PPIs)

### t042 · hi · cards · hard
**Q:** कार्ड कितने प्रकार के होते हैं?  
**Expected:** Three types: debit, credit and prepaid cards.  
**Evidence:** > There are three types of cards (a) debit, (b) credit, and (c) prepaid.  
**Source:** RBI – FAQs on Card Transactions

### t043 · hi · customer_rights · hard
**Q:** बैंक ग्राहकों के पाँच बुनियादी अधिकार कौन से हैं?  
**Expected:** Fair treatment; transparency, fair and honest dealing; suitability; privacy; grievance redress and compensation.  
**Evidence:** > These are: (i) Right to Fair Treatment; (ii) Right to Transparency; Fair and Honest Dealing; (iii) Right to Suitability; (iv) Right to Privacy; and (v) Right to Grievance Redress and Compensation.  
**Source:** RBI – Charter of Customer Rights (press release)

### t044 · hi · deposit_insurance · hard
**Q:** अगर मेरे दो अलग-अलग बैंकों में पैसे जमा हैं तो क्या बीमा अलग-अलग मिलेगा?  
**Expected:** Yes. The insurance limit is applied separately to the deposits in each bank.  
**Evidence:** > If you have deposits with more than one bank, deposit insurance coverage limit is applied separately to the deposits in each bank.  
**Source:** DICGC – Deposit Insurance FAQs

### t045 · hi · deposit_insurance · hard
**Q:** डीआईसीजीसी का जमा बीमा किन बैंकों पर लागू होता है?  
**Expected:** All commercial banks (including foreign bank branches, local area banks, RRBs) and all co-operative banks are insured by DICGC.  
**Evidence:** > FAQs Commercial Banks : All commercial banks including branches of foreign banks functioning in India, local area banks and regional rural banks are insured by the DICGC.  
**Source:** DICGC – Deposit Insurance FAQs

### t046 · hi · deposit_insurance · hard
**Q:** बैंक के परिसमापन में जाने पर डीआईसीजीसी जमाकर्ताओं का दावा कितने समय में चुकाता है?  
**Expected:** DICGC pays the liquidator the claim amount (up to Rs 5 lakh per depositor) within two months of receiving the claim list.  
**Evidence:** > If a bank goes into liquidation, DICGC is liable to pay to the liquidator the claim amount of each depositor up to Rupees five lakhs within two months from the date of receipt of claim list from the liquidator.  
**Source:** DICGC – Deposit Insurance FAQs

### t047 · hi · deposit_insurance · hard
**Q:** बैंक में जमा राशि पर बीमा कितने रुपये तक मिलता है?  
**Expected:** Up to Rs 5,00,000 (5 lakh) per depositor per bank, for principal and interest together.  
**Evidence:** > eposit received outside India Any amount, which has been specifically exempted by the corporation with the previous approval of Reserve Bank of India Each depositor in a bank is insured upto a maximum of ₹ 5,00,000 (Rupees Five Lakhs) for both principal and interest amount held by him in the same right and same capacity as on the date of liquidation/cancellation of bank's license or the date on which the scheme of amalgamation/merger/reconstruction  
**Evidence:** > Presently, each depositor in a bank is insured upto a maximum of ₹ 5,00,000 /- (Rupees Five Lakhs only) for both principal and interest amount held by him/her in the “same right and same capacity” as on · the date of liquidation/cancellation of a bank's licence or the date on which the scheme of amalgamation/merg  
**Source:** DICGC – Deposit Insurance FAQs; DICGC – Information Leaflet 2024-25

### t048 · hi · kyc · medium
**Q:** केवाईसी पहचानकर्ता से खाता खोलने के लिए क्या मेरी सहमति ज़रूरी है?  
**Expected:** Yes, the bank must obtain the customer's explicit consent to use the KYC Identifier.  
**Evidence:** > Yes, the RE is required to obtain customer’s explicit consent to use his/ her KYC Identifier for downloading KYC records from CKYCR for the purposes mentioned in reply to Q.  
**Evidence:** > क्या केवाईसी पहचानकर्ता का उपयोग करके खाता खोलने के लिए ग्राहकों की सहमति आवश्यक है?** **उत्तर.** हां, प्रश्न 14 और 15 के उत्तर में उल्लिखित उद्देश्यों के लिए सीकेवाईसीआर से केवाईसी रिकॉर्ड डाउनलोड करने के लिए ग्राहक के केवाईसी पहचानकर्ता का उपयोग करने के लिए आरई को ग्राहक की स्पष्ट सहमति प्राप्त करना आवश्यक है।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t049 · hi · kyc · medium
**Q:** क्या एक ही बैंक में हर नया खाता खोलने पर दोबारा केवाईसी दस्तावेज़ देने पड़ते हैं?  
**Expected:** No. An existing KYC-compliant customer need not resubmit KYC documents for another account with the same bank.  
**Evidence:** > No, if an existing KYC compliant customer of an RE desires to open another account or avail any other product/ service from the same RE, he is not required to submit any KYC document unless there is a change in the information with respect to his identity and/ or address.  
**Evidence:** > क्या ग्राहक को उसी आरई के साथ खोले गए प्रत्येक खाते के लिए केवाईसी दस्तावेज़ प्रस्तुत करने होंगे?** **उत्तर.** नहीं, यदि किसी आरई का कोई मौजूदा केवाईसी अनुपालक ग्राहक उसी आरई में दूसरा खाता खोलना चाहता है अथवा कोई अन्य उत्पाद/सेवा प्राप्त करना चाहता है, तो उसे कोई केवाईसी दस्तावेज़ जमा करने की आवश्यकता नहीं है, जब तक कि उसकी पहचान और/अथवा पते से संबंधित जानकारी में कोई बदलाव न हो।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t050 · hi · kyc · medium
**Q:** क्या केवाईसी के लिए आधार नंबर देना अनिवार्य है?  
**Expected:** No, Aadhaar is not mandatory for KYC, except where the customer wants to receive benefits or subsidies under notified schemes.  
**Evidence:** > However, in case the customer is desirous of receiving any benefit or subsidy under any scheme notified under section 7 of the Aadhaar (Targeted Delivery of Financial and Other subsidies, Benefits and Services) Act, 2016 (18 of 2016), the customer shall provide the Aadhaar number.  
**Evidence:** > क्या केवाईसी के लिए आधार संख्या अनिवार्य है** **उत्तर.** नहीं। तथापि, यदि ग्राहक आधार (वित्तीय और अन्य सहायिकियों, प्रसुविधाओं और सेवाओं का लक्ष्यित परिदान) अधिनियम, 2016 (2016 का 18) की धारा 7 के तहत अधिसूचित किसी भी योजना का कोई लाभ अथवा सब्सिडी प्राप्त करना चाहता है, तो ग्राहक को आधार संख्या प्रदान करनी होगी।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t051 · hi · kyc · medium
**Q:** क्या बैंक खाता खोलने के लिए केवाईसी कराना ज़रूरी है?  
**Expected:** Yes, KYC is mandatory when starting an account-based relationship and in other specified situations.  
**Evidence:** > Yes, KYC is mandatorily required to be carried out: at the time of commencement of an account-based relationship, i.e., opening any type of account with the RE; or when a walk-in-customer carries out occasional transaction of an amount equal to or exceeding ₹50,000 (whether conducted as a single tra  
**Evidence:** > एक विनियमित संस्था को केवाईसी कब करना आवश्यक है?** **उत्तर.** हाँ, केवाईसी अनिवार्य रूप से किया जाना है: (ए) खाता-आधारित संबंध की शुरुआत करते समय अर्थात विनियमित संस्था के साथ किसी भी प्रकार का खाता खोलते समय; अथवा (बी) जब कोई वॉक इन ग्राहक ₹50,000 के बराबर अथवा उससे अधिक राशि का कभी-कभार लेन-देन करता है (चाहे वह एकल लेन-देन हो अथवा कई लेन-देन जो आपस  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t052 · hi · kyc · medium
**Q:** नाम बदल गया है और आईडी में नया नाम नहीं है, तो खाता कैसे खुलेगा?  
**Expected:** Submit the OVD with the earlier name along with the Gazette notification or marriage certificate showing the name change.  
**Evidence:** > In such case, an OVD containing the earlier name along with a copy of the Gazette notification, or marriage certificate issued by the State Government, as applicable, indicating the change in name, can be submitted for opening the account.  
**Evidence:** > यदि नाम में परिवर्तन हुआ है और ओवीडी में नया नाम शामिल नहीं है, तो कोई खाता कैसे खोल सकता है?** **उत्तर.** ऐसे मामले में, खाता खोलने के लिए पूर्ववर्ती नाम का एक ओवीडी के साथ राजपत्र अधिसूचना की एक प्रति, अथवा राज्य सरकार द्वारा जारी विवाह प्रमाण पत्र, जैसा भी लागू हो, नाम में परिवर्तन का उल्लेख करते हुए प्रस्तुत किया जा सकता है।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t053 · hi · kyc · medium
**Q:** बैंक खाता खोलने के लिए कौन से दस्तावेज़ चाहिए?  
**Expected:** An officially valid document (OVD) or equivalent e-document for identity/address, plus the other documents listed (such as PAN/Form 60, photograph).  
**Evidence:** > Following documents are required for opening of an account by an individual: (a) any one of the following Officially Valid Documents (OVDs) or the equivalent e-document thereof, containing details of his name and address, viz., the passport, the driving licence, proof of possession of Aadhaar number, the Voter's Identity Ca  
**Evidence:** > किसी व्यक्ति द्वारा बैंक खाता खोलने के लिए कौन से दस्तावेज़ आवश्यक हैं?** **उत्तर.** किसी व्यक्ति द्वारा खाता खोलने के लिए निम्नलिखित दस्तावेज़ आवश्यक हैं: (ए) निम्नलिखित आधिकारिक रूप से मान्य दस्तावेज़ों (ओवीडी) में से कोई एक अथवा उसके समतुल्य ई-दस्तावेज़, जिसमें उसके नाम और पते का विवरण हो, जैसे: पासपोर्ट, ड्राइविंग लाइसेंस, आधार संख्या होने का प्रमाण, भारत के निर्वाचन आयोग द्वारा जारी मतदाता पहचान  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t054 · hi · kyc · medium
**Q:** वॉक-इन ग्राहक किसे कहते हैं?  
**Expected:** A person who has no account-based relationship with the bank but does transactions with it.  
**Evidence:** > A “Walk-in Customer” means a person who does not have an account-based relationship with the RE, but undertakes transactions with the RE.  
**Evidence:** > वाक-इन ग्राहक कौन है?** **उत्तर.** "वाक-इन ग्राहक" का अर्थ ऐसे व्यक्ति से है जिसका आरई के साथ खाता-आधारित संबंध नहीं है, लेकिन वह आरई के साथ लेन-देन करता है।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t055 · hi · kyc · medium
**Q:** संयुक्त खाते में क्या सभी खाताधारकों का केवाईसी होना ज़रूरी है?  
**Expected:** Yes. All account holders of a joint account must submit the KYC documents.  
**Evidence:** > Yes, documents as mentioned in reply to Q 5 above shall be submitted by all account holders of a joint account to the RE.  
**Evidence:** > क्या संयुक्त खाते के सभी खाताधारकों का केवाईसी करना आवश्यक है?** **उत्तर.** हाँ, उपरोक्त प्रश्न 5 के उत्तर में उल्लिखित दस्तावेज संयुक्त खाते के सभी खाताधारकों द्वारा आरई को प्रस्तुत किए जाएंगे।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t056 · hi · ombudsman · hard
**Q:** आरबीआई का टोल-फ्री शिकायत नंबर क्या है?  
**Expected:** Toll free number 14448 (IVRS available 24x7).  
**Evidence:** > The IVRS facility on Toll Free No. 14448 is available 24x7.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### t057 · hi · ombudsman · hard
**Q:** आरबीआई लोकपाल के पास शिकायत कैसे दर्ज करें?  
**Expected:** Online through the CMS portal at https://cms.rbi.org.in, by email to crpc@rbi.org.in, or by post to the CRPC in Chandigarh.  
**Evidence:** > Online: through the CMS portal at https://cms.rbi.org.in.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### t058 · hi · ombudsman · hard
**Q:** आरबीआई लोकपाल में शिकायत करने पर क्या कोई शुल्क लगता है?  
**Expected:** No. There is no charge or fee for filing or resolving complaints.  
**Evidence:** > There is no charge or fee for filing or resolving complaints under RB-IOS, 2026.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### t059 · hi · out_of_scope · easy
**Q:** आज सोने का भाव क्या है?  
**Expected:** NOT_COVERED (the documents do not answer this)  

### t060 · hi · out_of_scope · easy
**Q:** ईपीएफ का पैसा ऑनलाइन कैसे निकालें?  
**Expected:** NOT_COVERED (the documents do not answer this)  

### t061 · hi · out_of_scope · easy
**Q:** पैन कार्ड बनवाने की प्रक्रिया क्या है?  
**Expected:** NOT_COVERED (the documents do not answer this)  

### t062 · hinglish · cards · medium
**Q:** ATM se cash nikalne ki limit kaun tay karta hai?  
**Expected:** The card issuer decides the limits for ATM cash withdrawal and purchases; the cardholder can set limits within them.  
**Evidence:** > Ans: The limits on cash withdrawal at ATMs and for purchase of goods and services are decided by the card issuer.  
**Source:** RBI – FAQs on Card Transactions

### t063 · hinglish · cards · medium
**Q:** Cards kitne type ke hote hain?  
**Expected:** Three types: debit, credit and prepaid cards.  
**Evidence:** > There are three types of cards (a) debit, (b) credit, and (c) prepaid.  
**Source:** RBI – FAQs on Card Transactions

### t064 · hinglish · customer_rights · medium
**Q:** Bank customers ke paanch basic rights kaun se hain?  
**Expected:** Fair treatment; transparency, fair and honest dealing; suitability; privacy; grievance redress and compensation.  
**Evidence:** > These are: (i) Right to Fair Treatment; (ii) Right to Transparency; Fair and Honest Dealing; (iii) Right to Suitability; (iv) Right to Privacy; and (v) Right to Grievance Redress and Compensation.  
**Source:** RBI – Charter of Customer Rights (press release)

### t065 · hinglish · deposit_insurance · medium
**Q:** Agar mera principal 4,95,000 aur interest 4,000 hai toh kitna insured hoga?  
**Expected:** Rs 4,99,000 would be insured (principal plus accrued interest, within the Rs 5 lakh limit).  
**Evidence:** > For example, if an individual had an account with a principal amount of ₹ 4,95,000 plus accrued interest of ₹ 4,000, the total amount insured by the DICGC would be ₹4,99,000.  
**Source:** DICGC – Deposit Insurance FAQs

### t066 · hinglish · deposit_insurance · medium
**Q:** Kaun se deposits insurance mein cover nahi hote?  
**Expected:** Deposits of foreign and Central/State governments, inter-bank deposits and amounts due on deposits received outside India are not insured.  
**Evidence:** > deposits except the following types of deposits Deposits of foreign Governments; Deposits of Central/State Governments; Inter-bank deposits; Any amount due on account of any deposit received outside India Any amount, which has been specifically exempted by the corporation with the previous approval of Reserve Bank of India Each depositor in a bank is insured upto a  
**Source:** DICGC – Deposit Insurance FAQs

### t067 · hinglish · deposit_insurance · medium
**Q:** Mera bank DICGC se insured hai ya nahi, yeh kaise pata karu?  
**Expected:** The list of insured banks is published on the DICGC website.  
**Evidence:** > The list of insured banks is published on the DICGC website on the home page as well as under the ‘For Depositors’ Tab.  
**Source:** DICGC – Information Leaflet 2024-25

### t068 · hinglish · deposit_insurance · medium
**Q:** Mere do alag banks mein deposit hain, kya dono ka insurance alag milega?  
**Expected:** Yes. The insurance limit is applied separately to the deposits in each bank.  
**Evidence:** > If you have deposits with more than one bank, deposit insurance coverage limit is applied separately to the deposits in each bank.  
**Source:** DICGC – Deposit Insurance FAQs

### t069 · hinglish · kyc · medium
**Q:** Account ek branch se dusri branch mein transfer karne par kya naya KYC karna padega?  
**Expected:** No. KYC done by one branch remains valid for transfer to another branch of the same bank.  
**Evidence:** > KYC verification once done by one branch/ office of the RE shall be valid for transfer of the account to any other branch/ office of the same RE, provided full KYC verification has already been done for the concerned account and the same is not due for periodic updation.  
**Evidence:** > जब कोई ग्राहक अपना मौजूदा खाता आरई की किसी एक शाखा/कार्यालय से दूसरी शाखा/कार्यालय में स्थानांतरित करता है तो क्या नए सिरे से केवाईसी की आवश्यकता है?** **उत्तर.** आरई की किसी शाखा/कार्यालय द्वारा एक बार किया गया केवाईसी सत्यापन, उसी आरई की किसी अन्य शाखा/कार्यालय में खाते के स्थानांतरण के लिए मान्य होगा, बशर्ते कि संबंधित खाते का पूर्ण केवाईसी सत्यापन किया गया हो और उसमें आवधिक अद्यतनीकरण की आवश्यकता न हो।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t070 · hinglish · kyc · medium
**Q:** Bank account kholne ke liye kaun se documents chahiye?  
**Expected:** An officially valid document (OVD) or equivalent e-document for identity/address, plus the other documents listed (such as PAN/Form 60, photograph).  
**Evidence:** > Following documents are required for opening of an account by an individual: (a) any one of the following Officially Valid Documents (OVDs) or the equivalent e-document thereof, containing details of his name and address, viz., the passport, the driving licence, proof of possession of Aadhaar number, the Voter's Identity Ca  
**Evidence:** > किसी व्यक्ति द्वारा बैंक खाता खोलने के लिए कौन से दस्तावेज़ आवश्यक हैं?** **उत्तर.** किसी व्यक्ति द्वारा खाता खोलने के लिए निम्नलिखित दस्तावेज़ आवश्यक हैं: (ए) निम्नलिखित आधिकारिक रूप से मान्य दस्तावेज़ों (ओवीडी) में से कोई एक अथवा उसके समतुल्य ई-दस्तावेज़, जिसमें उसके नाम और पते का विवरण हो, जैसे: पासपोर्ट, ड्राइविंग लाइसेंस, आधार संख्या होने का प्रमाण, भारत के निर्वाचन आयोग द्वारा जारी मतदाता पहचान  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t071 · hinglish · kyc · medium
**Q:** KYC Identifier kya hota hai?  
**Expected:** A unique number or code assigned to a customer by the Central KYC Records Registry (CKYCR).  
**Evidence:** > KYC Identifier means the unique number or code assigned to a customer of an RE by the Central KYC Records Registry (CKYCR).  
**Evidence:** > यह ग्राहक के लिए कैसे उपयोगी है?** **उत्तर.** केवाईसी पहचानकर्ता का अर्थ है केंद्रीय केवाईसी रिकॉर्ड रजिस्ट्री (सीकेवाईसीआर) द्वारा आरई के ग्राहक को सौंपा गया एकमात्र नंबर अथवा कोड।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t072 · hinglish · kyc · medium
**Q:** Kya KYC ke liye Aadhaar number dena zaroori hai?  
**Expected:** No, Aadhaar is not mandatory for KYC, except where the customer wants to receive benefits or subsidies under notified schemes.  
**Evidence:** > However, in case the customer is desirous of receiving any benefit or subsidy under any scheme notified under section 7 of the Aadhaar (Targeted Delivery of Financial and Other subsidies, Benefits and Services) Act, 2016 (18 of 2016), the customer shall provide the Aadhaar number.  
**Evidence:** > क्या केवाईसी के लिए आधार संख्या अनिवार्य है** **उत्तर.** नहीं। तथापि, यदि ग्राहक आधार (वित्तीय और अन्य सहायिकियों, प्रसुविधाओं और सेवाओं का लक्ष्यित परिदान) अधिनियम, 2016 (2016 का 18) की धारा 7 के तहत अधिसूचित किसी भी योजना का कोई लाभ अथवा सब्सिडी प्राप्त करना चाहता है, तो ग्राहक को आधार संख्या प्रदान करनी होगी।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t073 · hinglish · kyc · medium
**Q:** Mere paas koi valid ID nahi hai, kya main bank account khol sakta hoon?  
**Expected:** Yes, the customer can open a 'Small Account' by giving a self-attested photograph and other prescribed details.  
**Evidence:** > In case a customer does not possess an OVD, he can still open a ‘Small Account’ with a bank.  
**Evidence:** > 'लघु खाता' क्या है?** **उत्तर.** यदि किसी ग्राहक के पास ओवीडी नहीं है, तब भी वह बैंक में 'लघु खाता' खोल सकता है।  
**Source:** RBI – FAQs on Master Direction on KYC (June 2025); RBI – केवाईसी संबंधी अक्सर पूछे जाने वाले प्रश्न (जून 2025)

### t074 · hinglish · ombudsman · medium
**Q:** Ombudsman ko email se complaint kahan bhejni hai?  
**Expected:** Send the complaint to crpc@rbi.org.in.  
**Evidence:** > E-mail: by sending the complaint to crpc@rbi.org.in.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### t075 · hinglish · ombudsman · medium
**Q:** Ombudsman scheme mein kaun si entities cover hoti hain?  
**Expected:** Banks, certain NBFCs, non-bank Prepaid Payment Instrument issuers and Credit Information Companies.  
**Evidence:** > The major categories covered are banks, certain NBFCs, non-bank Prepaid Payment Instrument issuers, and Credit Information Companies.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### t076 · hinglish · ombudsman · medium
**Q:** RBI Ombudsman ke paas complaint online kaise karein?  
**Expected:** Online through the CMS portal at https://cms.rbi.org.in, by email to crpc@rbi.org.in, or by post to the CRPC in Chandigarh.  
**Evidence:** > Online: through the CMS portal at https://cms.rbi.org.in.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### t077 · hinglish · ombudsman · medium
**Q:** RBI Ombudsman kitne tak compensation de sakta hai?  
**Expected:** Up to Rs 30 lakh for consequential loss.  
**Evidence:** > However, for any consequential loss suffered by the complainant, the RBI Ombudsman has the power to provide compensation up to Rs 30 lakh.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### t078 · hinglish · ombudsman · medium
**Q:** RBI ka toll free complaint helpline number kya hai?  
**Expected:** Toll free number 14448 (IVRS available 24x7).  
**Evidence:** > The IVRS facility on Toll Free No. 14448 is available 24x7.  
**Source:** RBI – Integrated Ombudsman Scheme 2026 FAQs (PDF)

### t079 · hinglish · out_of_scope · easy
**Q:** Home loan ke liye sabse sasta interest kaun sa bank deta hai?  
**Expected:** NOT_COVERED (the documents do not answer this)  

### t080 · hinglish · out_of_scope · easy
**Q:** ITR file karne ki last date kya hai?  
**Expected:** NOT_COVERED (the documents do not answer this)  

### t081 · hinglish · out_of_scope · easy
**Q:** Kaun sa share kharidna chahiye?  
**Expected:** NOT_COVERED (the documents do not answer this)  
