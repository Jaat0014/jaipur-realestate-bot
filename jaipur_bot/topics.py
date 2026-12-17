"""Curated bank of Jaipur real estate educational topics, localities, myths, and polls."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class EducationalTopic:
    """Represents a structured evergreen educational topic for Jaipur real estate."""

    topic_id: str
    category: str  # "rules", "locality", "buyer_guide", "myth_buster", "glossary"
    title_en: str
    title_hi: str
    key_points_en: tuple[str, ...]
    key_points_hi: tuple[str, ...]
    takeaway_en: str
    takeaway_hi: str
    hashtags: str


@dataclass(frozen=True)
class PollTopic:
    """Represents an interactive Telegram poll or quiz about Jaipur real estate."""

    poll_id: str
    question_en: str
    question_hi: str
    options_en: tuple[str, ...]
    options_hi: tuple[str, ...]
    is_quiz: bool = False
    correct_option_id: int | None = None
    explanation_en: str = ""
    explanation_hi: str = ""


TOPICS: tuple[EducationalTopic, ...] = (
    EducationalTopic(
        topic_id="jda_patta_vs_society_patta",
        category="rules",
        title_en="JDA Patta vs. Society Patta in Jaipur: What Is the Difference?",
        title_hi="जयपुर में JDA पट्टा बनाम सोसायटी पट्टा: मुख्य अंतर समझें",
        key_points_en=(
            "JDA Patta is issued directly by the Jaipur Development Authority after legal land conversion and layout approval.",
            "Society Patta is issued by a housing cooperative society; banks and buyers inspect whether the underlying colony is JDA-approved or regularized.",
            "Always verify the colony status, chain of title, and whether 90A/90B conversion is complete before paying any token money.",
        ),
        key_points_hi=(
            "JDA पट्टा सीधे जयपुर विकास प्राधिकरण (JDA) द्वारा वैध भूमि रूपांतरण और लेआउट मंजूरी के बाद जारी किया जाता है।",
            "सोसायटी पट्टा हाउसिंग कोऑपरेटिव सोसायटी देती है; इसमें यह जांचना जरूरी है कि कॉलोनी JDA से स्वीकृत या नियमित है या नहीं।",
            "टोकन मनी देने से पहले कॉलोनी का स्टेटस, मालिकाना हक की चेन और 90A/90B रूपांतरण जरूर जांचें।",
        ),
        takeaway_en="Bank loan eligibility and resale liquidity are generally much stronger when a property carries an approved JDA Patta.",
        takeaway_hi="JDA अप्रूव्ड पट्टे वाली प्रॉपर्टी पर बैंक लोन और भविष्य में रीसेल की संभावना बेहतर रहती है।",
        hashtags="#JaipurRealEstate #JDAPatta #PropertyEducation #Jaipur",
    ),
    EducationalTopic(
        topic_id="section_90a_90b_rajasthan",
        category="rules",
        title_en="What Does Section 90A / 90B Land Conversion Mean in Rajasthan?",
        title_hi="राजस्थान में धारा 90A / 90B भूमि रूपांतरण क्या होता है?",
        key_points_en=(
            "Under the Rajasthan Land Revenue Act, agricultural land cannot legally be developed into residential or commercial plots without formal conversion.",
            "Section 90B historically governed surrender of agricultural rights for non-agricultural use; Section 90A provides the updated legal mechanism for urban land conversion.",
            "Without valid conversion records, a residential colony may lack civic approvals, road widths, and clear registry eligibility.",
        ),
        key_points_hi=(
            "राजस्थान भू-राजस्व अधिनियम के तहत कृषि भूमि को बिना वैध रूपांतरण के आवासीय या कमर्शियल प्लॉट में नहीं बदला जा सकता।",
            "धारा 90B (और वर्तमान प्रावधानों में 90A) के तहत कृषि भूमि को गैर-कृषि उपयोग के लिए समर्पित/रूपांतरित किया जाता है।",
            "वैध रूपांतरण के बिना कॉलोनी को सड़क, बिजली-पानी और स्पष्ट रजिस्ट्री की मंजूरी में परेशानी आ सकती है।",
        ),
        takeaway_en="Always ask for the 90A/90B conversion order number and verify it on official JDA or Rajasthan government portals.",
        takeaway_hi="खरीदने से पहले 90A/90B रूपांतरण आदेश संख्या मांगें और सरकारी/JDA रिकॉर्ड से मिलान करें।",
        hashtags="#RajasthanRealEstate #Section90B #JDAJaipur #BuyerAwareness",
    ),
    EducationalTopic(
        topic_id="rera_rajasthan_check",
        category="buyer_guide",
        title_en="How to Verify a Project on RERA Rajasthan Before Booking",
        title_hi="बुकिंग से पहले RERA राजस्थान पर प्रोजेक्ट कैसे जांचें?",
        key_points_en=(
            "Check the RERA registration number on rera.rajasthan.gov.in rather than relying only on brochures.",
            "Inspect the sanctioned building plan, completion deadline, and quarterly progress reports uploaded by the promoter.",
            "Review any pending complaints or lapsed registration flags listed on the official portal.",
        ),
        key_points_hi=(
            "सिर्फ ब्रोशर पर भरोसा करने के बजाय rera.rajasthan.gov.in पर RERA रजिस्ट्रेशन नंबर जरूर चेक करें।",
            "पोर्टल पर स्वीकृत नक्शा, प्रोजेक्ट पूरा होने की तारीख और त्रैमासिक प्रगति रिपोर्ट देखें।",
            "यह भी जांचें कि प्रोजेक्ट के खिलाफ कोई लंबित शिकायत या अवधि समाप्त होने का अलर्ट तो नहीं है।",
        ),
        takeaway_en="RERA verification takes five minutes online and protects buyers from unapproved floors or shifting delivery dates.",
        takeaway_hi="ऑनलाइन RERA जांच में 5 मिनट लगते हैं और यह अधूरी जानकारी या देरी के जोखिम से बचाती है।",
        hashtags="#RERARajasthan #JaipurRealEstate #HomeBuyerTips",
    ),
    EducationalTopic(
        topic_id="dlc_rate_jaipur_explained",
        category="glossary",
        title_en="What Is DLC Rate in Jaipur and Why Does It Matter?",
        title_hi="जयपुर में DLC रेट क्या होता है और यह क्यों जरूरी है?",
        key_points_en=(
            "DLC (District Level Committee) rate is the minimum government-assessed valuation per square meter/yard in a locality for stamp duty calculation.",
            "Even if a deal is negotiated below DLC, stamp duty and registration charges are calculated on at least the applicable DLC value.",
            "DLC rates vary by colony, road width (main road vs. interior lane), and land-use category (residential vs. commercial).",
        ),
        key_points_hi=(
            "DLC (जिला स्तरीय समिति) दर किसी क्षेत्र में स्टांप ड्यूटी की गणना के लिए सरकार द्वारा तय न्यूनतम मूल्य होता है।",
            "भले ही सौदा DLC से कम में हो, लेकिन स्टांप ड्यूटी और रजिस्ट्रेशन शुल्क कम से कम DLC मूल्य पर ही लगता है।",
            "DLC दर कॉलोनी, सड़क की चौड़ाई (मुख्य मार्ग बनाम अंदरूनी गली) और उपयोग (आवासीय/व्यावसायिक) के अनुसार बदलती है।",
        ),
        takeaway_en="Checking current DLC rates on the Rajasthan e-Panjiyan portal helps estimate exact registration costs upfront.",
        takeaway_hi="खरीद से पहले ई-पंजीयन पोर्टल पर DLC दर देखने से रजिस्ट्री खर्च का सही अंदाजा मिल जाता है।",
        hashtags="#DLCRate #JaipurProperty #StampDuty #RealEstateEducation",
    ),
    EducationalTopic(
        topic_id="carpet_vs_super_builtup",
        category="glossary",
        title_en="Carpet Area vs. Built-Up vs. Super Built-Up Area Explained",
        title_hi="कार्पेट एरिया, बिल्ट-अप और सुपर बिल्ट-अप एरिया में अंतर",
        key_points_en=(
            "Carpet Area is the actual usable floor space inside your apartment walls (excluding balconies and common areas).",
            "Built-Up Area adds wall thickness and private balconies/utility spaces to the carpet area.",
            "Super Built-Up Area adds a proportionate share of lobbies, staircases, lift shafts, and clubhouse—often creating a 20% to 35% loading gap.",
        ),
        key_points_hi=(
            "कार्पेट एरिया घर की अंदरूनी दीवारों के बीच का वास्तविक उपयोग योग्य क्षेत्र होता है।",
            "बिल्ट-अप एरिया में कार्पेट एरिया के साथ दीवारों की मोटाई और बालकनी का हिस्सा जुड़ता है।",
            "सुपर बिल्ट-अप एरिया में लॉबी, सीढ़ियां, लिफ्ट और कॉमन स्पेस का अनुपात जुड़ता है, जिससे लोडिंग 20%-35% तक हो सकती है।",
        ),
        takeaway_en="Under RERA rules, apartments should be quoted and sold based on Carpet Area so buyers can compare projects fairly.",
        takeaway_hi="RERA नियमों के अनुसार फ्लैट की तुलना हमेशा कार्पेट एरिया के आधार पर करनी चाहिए।",
        hashtags="#CarpetArea #JaipurFlats #RealEstateBasics #RERA",
    ),
    EducationalTopic(
        topic_id="jagatpura_corridor_profile",
        category="locality",
        title_en="Locality Guide: Why Jagatpura Remains a Key Jaipur Residential Belt",
        title_hi="एरिया गाइड: जयपुर में जगतपुरा आवासीय क्षेत्र के रूप में क्यों चर्चित है?",
        key_points_en=(
            "Proximity to Jaipur International Airport, Sitapura Industrial/IT zone, and Tonk Road drives steady end-user and student/working-professional housing demand.",
            "Connectivity links via Mahal Road, JLN Marg, and the Ring Road corridor connect Jagatpura with central and southern Jaipur.",
            "When studying any sector in Jagatpura, buyers should verify JDA sector road alignment, water supply source, and drainage infrastructure.",
        ),
        key_points_hi=(
            "जयपुर एयरपोर्ट, सीतापुरा इंडस्ट्रियल/आईटी क्षेत्र और टोंक रोड के पास होने से यहां कामकाजी लोगों और परिवारों की लगातार मांग रहती है।",
            "महल रोड, JLN मार्ग और रिंग रोड से जुड़ाव जगतपुरा को शहर के अन्य हिस्सों से जोड़ता है।",
            "किसी भी सेक्टर को समझते समय JDA सेक्टर रोड प्लान, पेयजल व्यवस्था और ड्रेनेज की स्थिति देखना महत्वपूर्ण है।",
        ),
        takeaway_en="Infrastructure access helps demand, but sector-level civic amenities and legal title always decide long-term livability.",
        takeaway_hi="बेहतर कनेक्टिविटी मांग बढ़ाती है, लेकिन सेक्टर की बुनियादी सुविधाएं और वैध कागजात असली आधार होते हैं।",
        hashtags="#Jagatpura #JaipurLocality #JaipurInfrastructure #RealEstateInfo",
    ),
    EducationalTopic(
        topic_id="vaishali_nagar_profile",
        category="locality",
        title_en="Locality Guide: Understanding Vaishali Nagar & Its Expansion Belts",
        title_hi="एरिया गाइड: वैशाली नगर और इसके विस्तार क्षेत्रों को समझें",
        key_points_en=(
            "Vaishali Nagar is an established western Jaipur hub known for schools, hospitals, retail high streets, and strong end-user livability.",
            "Newer residential growth has expanded westward along Gandhi Path West, Sirsi Road, and Ajmer Road link corridors.",
            "Because established pockets have higher entry costs, older vs. newer pockets differ widely in road width, parking availability, and density.",
        ),
        key_points_hi=(
            "वैशाली नगर पश्चिमी जयपुर का स्थापित इलाका है, जो स्कूलों, अस्पतालों और मजबूत स्थानीय बाजार के लिए जाना जाता है।",
            "नया विस्तार मुख्य रूप से गांधी पथ वेस्ट, सिरसी रोड और अजमेर रोड लिंक कॉरिडोर की ओर देखा गया है।",
            "पुराने और नए पॉकेट्स में सड़क की चौड़ाई, पार्किंग और आबादी के घनत्व में बड़ा अंतर हो सकता है।",
        ),
        takeaway_en="Separate core Vaishali Nagar from peripheral extension areas when comparing infrastructure and price-per-sq-ft benchmarks.",
        takeaway_hi="तुलना करते समय मुख्य वैशाली नगर और बाहरी विस्तार क्षेत्रों की सुविधाओं को अलग-अलग आंकें।",
        hashtags="#VaishaliNagar #JaipurRealEstate #WestJaipur #CityGuide",
    ),
    EducationalTopic(
        topic_id="ajmer_road_corridor_profile",
        category="locality",
        title_en="Corridor Watch: What Drives Growth Along Ajmer Road, Jaipur",
        title_hi="कॉरिडोर गाइड: जयपुर के अजमेर रोड बेल्ट में विकास के मुख्य कारक",
        key_points_en=(
            "NH-48 (Delhi–Jaipur–Ajmer highway) and Mahindra World City SEZ anchor employment and logistics activity along the western corridor.",
            "Elevated road stretches and Ring Road access reduce cross-city bottlenecks for commuters moving between central Jaipur and outer townships.",
            "Because large land parcels exist beyond Bhankrota, checking JDA Master Plan zoning and public transport reach is essential.",
        ),
        key_points_hi=(
            "NH-48 हाईवे और महिंद्रा वर्ल्ड सिटी SEZ इस पश्चिमी कॉरिडोर में रोजगार और लॉजिस्टिक्स गतिविधि के प्रमुख आधार हैं।",
            "एलिवेटेड रोड और रिंग रोड से मुख्य शहर व बाहरी टाउनशिप के बीच आवागमन आसान हुआ है।",
            "भांकरोटा से आगे बड़े क्षेत्रों में JDA मास्टर प्लान जोनिंग और पब्लिक ट्रांसपोर्ट पहुंच की जांच जरूर करें।",
        ),
        takeaway_en="Highway corridors often see long holding horizons; focus on active habitation, water table, and JDA Master Plan 2025/2047 alignment.",
        takeaway_hi="हाईवे कॉरिडोर में समय लगता है—इसलिए बसावट, पानी की उपलब्धता और JDA मास्टर प्लान जरूर देखें।",
        hashtags="#AjmerRoad #JaipurCorridors #MasterPlan #JaipurInfo",
    ),
    EducationalTopic(
        topic_id="tonk_road_sitapura_profile",
        category="locality",
        title_en="Corridor Watch: Tonk Road, Pratap Nagar & Sitapura Belt",
        title_hi="कॉरिडोर गाइड: टोंक रोड, प्रताप नगर और सीतापुरा बेल्ट",
        key_points_en=(
            "Tonk Road hosts major educational institutions, JECC, Sitapura Industrial Area, and large Rajasthan Housing Board (RHB) sectors in Pratap Nagar.",
            "Planned Jaipur Metro expansion discussions and BRT/highway connectivity keep south Jaipur actively watched by homebuyers.",
            "RHB properties and private townships follow different allotment/transfer paperwork—always check lease deed and NOC norms.",
        ),
        key_points_hi=(
            "टोंक रोड पर बड़े शैक्षणिक संस्थान, JECC, सीतापुरा इंडस्ट्रियल एरिया और प्रताप नगर के राजस्थान हाउसिंग बोर्ड (RHB) सेक्टर स्थित हैं।",
            "प्रस्तावित मेट्रो विस्तार और प्रमुख हाईवे कनेक्टिविटी के कारण दक्षिण जयपुर चर्चा में रहता है।",
            "RHB और निजी टाउनशिप के दस्तावेज व ट्रांसफर नियम अलग होते हैं—लीज डीड और NOC नियम जरूर समझें।",
        ),
        takeaway_en="Industrial and education hubs create steady rental ecosystems, but verify commute comfort and local municipal services.",
        takeaway_hi="शिक्षा और औद्योगिक केंद्र किराये की मांग को सहारा देते हैं, फिर भी स्थानीय नगर निगम सेवाएं अवश्य जांचें।",
        hashtags="#TonkRoad #PratapNagar #Sitapura #JaipurRealEstate",
    ),
    EducationalTopic(
        topic_id="jaipur_ring_road_impact",
        category="locality",
        title_en="How the Jaipur Ring Road Shapes Urban Growth & Land Use",
        title_hi="जयपुर रिंग रोड शहर के विस्तार और लैंड-यूज को कैसे प्रभावित कर रहा है?",
        key_points_en=(
            "The southern Ring Road links Ajmer Road, Tonk Road, and Agra Road, diverting heavy freight traffic outside core Jaipur neighborhoods.",
            "Peripheral nodes near Ring Road interchanges attract warehousing, logistics, and plotted development proposals.",
            "Not every plot advertised 'near Ring Road' falls in a residential zone—always verify whether land falls under Green Belt, Ecological Zone, or Residential Zone.",
        ),
        key_points_hi=(
            "दक्षिणी रिंग रोड अजमेर रोड, टोंक रोड और आगरा रोड को जोड़ता है और भारी ट्रैफिक को मुख्य शहर से बाहर रखता है।",
            "रिंग रोड इंटरचेंज के आसपास वेयरहाउसिंग, लॉजिस्टिक्स और प्लॉटेड डेवलपमेंट की गतिविधियां बढ़ रही हैं।",
            "'रिंग रोड के पास' हर प्लॉट आवासीय नहीं होता—ग्रीन बेल्ट, इकोलॉजिकल जोन या रेजिडेंशियल जोन की जांच जरूरी है।",
        ),
        takeaway_en="Proximity to a highway interchange is only useful when JDA Master Plan zoning permits residential development there.",
        takeaway_hi="रिंग रोड से दूरी से ज्यादा जरूरी यह है कि JDA मास्टर प्लान में उस जमीन का उपयोग आवासीय अनुमत हो।",
        hashtags="#JaipurRingRoad #JDAMasterPlan #JaipurDevelopment #RealEstateFacts",
    ),
    EducationalTopic(
        topic_id="sikar_road_vidhyadhar_profile",
        category="locality",
        title_en="North Jaipur Focus: Sikar Road, VKI & Vidyadhar Nagar Dynamics",
        title_hi="उत्तरी जयपुर गाइड: सीकर रोड, VKI और विद्याधर नगर की स्थिति",
        key_points_en=(
            "Vidyadhar Nagar offers planned JDA sectors and wide internal roads, while Sikar Road connects north Jaipur toward Chomu and Ring Road north alignment.",
            "Vishwakarma Industrial Area (VKI) creates strong workforce housing and commercial warehousing demand nearby.",
            "Buyers evaluating plots along Sikar Road should inspect traffic bottlenecks at major junctions and groundwater/drainage conditions.",
        ),
        key_points_hi=(
            "विद्याधर नगर अपनी योजनाबद्ध JDA सेक्टर कॉलोनियों और चौड़ी सड़कों के लिए जाना जाता है, जबकि सीकर रोड उत्तरी जयपुर को जोड़ता है।",
            "विश्वकर्मा इंडस्ट्रियल एरिया (VKI) के कारण आसपास कामकाजी आवास और गोदामों की मांग बनी रहती है।",
            "सीकर रोड बेल्ट में ट्रैफिक दबाव, जंक्शन कनेक्टिविटी और जलभराव की स्थिति देखना समझदारी है।",
        ),
        takeaway_en="North Jaipur blends established planned sectors with industrial-driven corridors—evaluate noise, traffic, and civic upkeep carefully.",
        takeaway_hi="उत्तरी जयपुर में सुनियोजित सेक्टर और औद्योगिक क्षेत्र साथ-साथ हैं—ट्रैफिक और नागरिक सुविधाओं का आकलन जरूरी है।",
        hashtags="#SikarRoad #VidyadharNagar #NorthJaipur #JaipurRealEstate",
    ),
    EducationalTopic(
        topic_id="encumbrance_chain_of_title",
        category="buyer_guide",
        title_en="What Is a Chain of Title & Why You Must Check 15–30 Years of Records",
        title_hi="चेन ऑफ टाइटल (Chain of Title) क्या है और 15–30 साल के रिकॉर्ड क्यों जांचें?",
        key_points_en=(
            "A Chain of Title traces every previous owner from original allotment/patta through every sale deed, gift deed, or inheritance transfer.",
            "Missing links, unregistered agreements to sell, or uncancelled mortgages can block bank loans or trigger legal disputes years later.",
            "An Encumbrance Certificate / Sub-Registrar search confirms whether the property has registered loans, liens, or court attachments.",
        ),
        key_points_hi=(
            "चेन ऑफ टाइटल मूल पट्टे/आवंटन से लेकर अब तक के हर मालिक, सेल डीड, गिफ्ट डीड या उत्तराधिकार ट्रांसफर का पूरा रिकॉर्ड होता है।",
            "रिकॉर्ड में एक भी कड़ी अधूरी होने या पुराना लोन बंद न होने पर भविष्य में बैंक लोन और कानूनी विवाद हो सकते हैं।",
            "सब-रजिस्ट्रार कार्यालय से जांच/भार-मुक्त प्रमाणपत्र बताता है कि प्रॉपर्टी पर कोई पंजीकृत बंधक या विवाद तो नहीं है।",
        ),
        takeaway_en="Have an independent property lawyer verify original title documents—not just photocopies—before signing a sale agreement.",
        takeaway_hi="एग्रीमेंट से पहले फोटोकॉपी नहीं, बल्कि स्वतंत्र वकील से मूल दस्तावेजों की जांच कराना सुरक्षित रहता है।",
        hashtags="#PropertyDocuments #LegalChecklist #JaipurHomeBuyers",
    ),
    EducationalTopic(
        topic_id="myth_agreement_to_sell_ownership",
        category="myth_buster",
        title_en="Myth Buster: Does a Notarized Agreement or Power of Attorney Give Ownership?",
        title_hi="मिथक बनाम सच: क्या नोटरी एग्रीमेंट या GPA से मालिकाना हक मिल जाता है?",
        key_points_en=(
            "Myth: Buying a plot on a Rs. 100/500 stamp paper notarized agreement or General Power of Attorney (GPA) makes you the legal owner.",
            "Fact: Under Indian law (Transfer of Property Act & Supreme Court rulings), immovable property ownership transfers only through a properly stamped, registered Sale Deed.",
            "Unregistered GPAs or 'ikraarnama' deals cannot pass clear legal title and are frequently rejected by banks.",
        ),
        key_points_hi=(
            "मिथक: स्टांप पेपर पर नोटरी एग्रीमेंट या जनरल पावर ऑफ अटॉर्नी (GPA) बनवाने से प्रॉपर्टी का मालिकाना हक मिल जाता है।",
            "सच: भारतीय कानून और सुप्रीम कोर्ट के निर्णयों के अनुसार अचल संपत्ति का वैध स्वामित्व केवल पंजीकृत सेल डीड (रजिस्ट्री) से ही मिलता है।",
            "गैर-पंजीकृत इकरारनामा या GPA कानूनी सुरक्षा नहीं देते और बैंक इन पर लोन नहीं देते।",
        ),
        takeaway_en="Always insist on a registered Sale Deed (or valid registered lease/patta transfer) at the Sub-Registrar office.",
        takeaway_hi="संपत्ति खरीदते समय हमेशा सब-रजिस्ट्रार कार्यालय में वैध पंजीकृत रजिस्ट्री/ट्रांसफर ही कराएं।",
        hashtags="#MythBuster #PropertyLawIndia #JaipurRealEstate #BuyerSafety",
    ),
    EducationalTopic(
        topic_id="myth_high_fdi_or_guaranteed_return",
        category="myth_buster",
        title_en="Myth Buster: Beware of 'Guaranteed Double Return in 2 Years' Plot Pitches",
        title_hi="मिथक बनाम सच: '2 साल में पैसा डबल' जैसे प्लॉट दावों से सावधान रहें",
        key_points_en=(
            "No real estate market—including Jaipur—can legitimately guarantee fixed appreciation percentages over short horizons.",
            "Aggressive return promises often mask unapproved agricultural subdivisions, missing approach roads, or overpriced peripheral parcels.",
            "Real appreciation comes from livable infrastructure, legal clarity (JDA/RERA), real end-user demand, and fair entry price.",
        ),
        key_points_hi=(
            "जयपुर सहित किसी भी रियल एस्टेट बाजार में कम समय में निश्चित मुनाफे की कानूनी गारंटी नहीं होती।",
            "अत्यधिक रिटर्न के दावों के पीछे अक्सर बिना मंजूरी वाली कॉलोनी, सड़क की कमी या ऊंचे दाम छिपे हो सकते हैं।",
            "वास्तविक मूल्य वृद्धि मजबूत बुनियादी ढांचे, वैध कागजात (JDA/RERA) और वास्तविक बसावट से आती है।",
        ),
        takeaway_en="Evaluate any property on legal status, surrounding habitation, and comparable DLC/resale prices—not marketing slogans.",
        takeaway_hi="मार्केटिंग दावों के बजाय कागजात की वैधता, आसपास की बसावट और वास्तविक तुलना के आधार पर निर्णय लें।",
        hashtags="#InvestorEducation #JaipurRealEstate #FinancialLiteracy",
    ),
    EducationalTopic(
        topic_id="jda_master_plan_zoning",
        category="rules",
        title_en="Why Checking the JDA Master Plan Zoning Map Saves Buyers From Mistakes",
        title_hi="खरीदने से पहले JDA मास्टर प्लान जोनिंग मैप देखना क्यों जरूरी है?",
        key_points_en=(
            "Jaipur Development Authority assigns specific land-use zones: Residential, Commercial, Mixed-Use, Industrial, Ecological/Green Belt, or Institutional.",
            "If a parcel falls in a Green Belt, Agricultural, or proposed road/facility widening area, residential construction can face demolition or sealing risk.",
            "Sector road alignments (60 ft, 80 ft, 100 ft, 160 ft) shown in the Master Plan directly affect future setbacks and acquisition.",
        ),
        key_points_hi=(
            "JDA मास्टर प्लान में हर जमीन का उपयोग तय होता है—जैसे आवासीय, कमर्शियल, मिक्स्ड-यूज, औद्योगिक या ग्रीन बेल्ट/इकोलॉजिकल जोन।",
            "यदि जमीन ग्रीन बेल्ट या प्रस्तावित सेक्टर रोड में आती है, तो निर्माण और वैधता में गंभीर समस्या आ सकती है।",
            "मास्टर प्लान में दर्शाई गई सेक्टर सड़कों की चौड़ाई से भविष्य के सेटबैक और भूमि अधिग्रहण का भी पता चलता है।",
        ),
        takeaway_en="Verify exact Khasra/plot location against the official JDA Master Plan map before finalizing any outer-Jaipur land deal.",
        takeaway_hi="शहर के बाहरी हिस्सों में जमीन देखने से पहले खसरा नंबर को आधिकारिक JDA मास्टर प्लान पर जरूर मिलान करें।",
        hashtags="#JDAMasterPlan #JaipurZoning #RealEstateEducation",
    ),
    EducationalTopic(
        topic_id="plot_vs_apartment_jaipur",
        category="buyer_guide",
        title_en="Independent Plot vs. Apartment in Jaipur: Key Trade-Offs to Understand",
        title_hi="जयपुर में स्वतंत्र प्लॉट बनाम अपार्टमेंट: व्यावहारिक अंतर समझें",
        key_points_en=(
            "Plots offer full land ownership, flexibility to build later, and zero monthly society maintenance—but require active security/boundary management.",
            "Apartments offer ready security, power backup, shared amenities, and easier rental management—but incur ongoing maintenance and depreciating building structure.",
            "In Jaipur, peripheral plots carry higher title/encroachment due diligence needs, while apartments require RERA and builder track-record checks.",
        ),
        key_points_hi=(
            "प्लॉट में जमीन का पूरा मालिकाना हक और भविष्य में अपनी जरूरत से निर्माण की आजादी मिलती है, पर बाउंड्री और सुरक्षा की देखरेख खुद करनी होती है।",
            "अपार्टमेंट में सुरक्षा, पावर बैकअप और तैयार सुविधाएं मिलती हैं, लेकिन मासिक मेंटेनेंस और बिल्डिंग की उम्र जैसे पहलू जुड़े होते हैं।",
            "प्लॉट में कागजात व कब्जे की जांच, और फ्लैट में RERA व निर्माण गुणवत्ता की जांच सबसे अहम होती है।",
        ),
        takeaway_en="Match the property type to your time horizon, maintenance comfort, and whether your family wants immediate livability.",
        takeaway_hi="चयन अपनी समय-सीमा, मेंटेनेंस क्षमता और तुरंत रहने की जरूरत के हिसाब से करें।",
        hashtags="#PlotVsFlat #JaipurHousing #BuyerGuide",
    ),
    EducationalTopic(
        topic_id="home_loan_sanction_vs_legal_check",
        category="buyer_guide",
        title_en="Does Bank Loan Approval Mean a Property Is 100% Legally Safe?",
        title_hi="क्या बैंक लोन मंजूर होने का मतलब प्रॉपर्टी 100% सुरक्षित है?",
        key_points_en=(
            "Banks conduct legal and technical checks before sanctioning a loan, which filters out many obvious defects.",
            "However, banks mainly verify whether the asset covers their loan risk—they do not guarantee zero boundary disputes, unpaid society dues, or hidden family claims.",
            "Independent due diligence (title search, tax receipts, physical measurement on site) remains the buyer's responsibility.",
        ),
        key_points_hi=(
            "बैंक लोन देने से पहले अपनी लीगल और टेक्निकल जांच करते हैं, जिससे कई बड़ी कमियां पकड़ में आ जाती हैं।",
            "फिर भी बैंक मुख्य रूप से अपने लोन की सुरक्षा देखता है; वह सीमा विवाद, बकाया शुल्क या पारिवारिक दावों की पूरी गारंटी नहीं देता।",
            "मौके पर नाप-जोख, टैक्स रसीद और स्वतंत्र कानूनी जांच कराना खरीदार की ही जिम्मेदारी है।",
        ),
        takeaway_en="Treat bank loan approval as a helpful first filter, never as a substitute for your own legal and site inspection.",
        takeaway_hi="बैंक अप्रूवल को एक सकारात्मक संकेत मानें, लेकिन अपनी स्वतंत्र जांच का विकल्प न समझें।",
        hashtags="#HomeLoanTips #PropertyDueDiligence #JaipurRealEstate",
    ),
    EducationalTopic(
        topic_id="stamp_duty_women_concession_rajasthan",
        category="rules",
        title_en="How Registration & Stamp Duty Planning Works for Rajasthan Homebuyers",
        title_hi="राजस्थान में प्रॉपर्टी रजिस्ट्रेशन और स्टांप ड्यूटी के बुनियादी नियम",
        key_points_en=(
            "Stamp duty and registration fees in Rajasthan are state-regulated charges paid at the time of Sale Deed registration.",
            "Rajasthan historically offers stamp duty concessions when property is registered in a woman's name (verify current Rajasthan Finance Act percentages before budgeting).",
            "Budget an extra 7%–9% above property price for stamp duty, registration, and legal/documentation overheads.",
        ),
        key_points_hi=(
            "राजस्थान में स्टांप ड्यूटी और पंजीकरण शुल्क राज्य सरकार के नियमों के अनुसार रजिस्ट्री के समय देय होते हैं।",
            "राज्य में महिला के नाम रजिस्ट्री कराने पर स्टांप ड्यूटी में रियायत का प्रावधान रहा है (वर्तमान दरों की पुष्टि ताजा सरकारी आदेश से करें)।",
            "प्रॉपर्टी की कीमत के अलावा रजिस्ट्री व कानूनी खर्चों के लिए अलग से बजट रखना जरूरी है।",
        ),
        takeaway_en="Confirm exact prevailing Rajasthan stamp duty slabs on the official Registration & Stamps Department portal before closing.",
        takeaway_hi="अंतिम भुगतान से पहले राजस्थान पंजीयन एवं मुद्रांक विभाग की आधिकारिक दरें अवश्य जांच लें।",
        hashtags="#RajasthanStampDuty #PropertyRegistration #JaipurBuyers",
    ),
    EducationalTopic(
        topic_id="jaipur_metro_water_civic_check",
        category="buyer_guide",
        title_en="5 Practical Site Checks Every Jaipur Property Learner Should Know",
        title_hi="जयपुर में किसी भी इलाके को परखने के 5 व्यावहारिक पैमाने",
        key_points_en=(
            "1. Water source: Check whether Bisalpur pipeline supply is active or the area depends solely on tankers/borewells.",
            "2. Monsoon drainage: Ask neighbors or visit after rain to see if internal roads face waterlogging.",
            "3. Road width & electricity: Verify actual paved road width on site versus what appears on the layout map.",
            "4. Public transit & daily essentials: Measure real travel time to hospitals, schools, and main arterial roads.",
            "5. Habitation ratio: Check how many families actually live there today versus empty plotted land.",
        ),
        key_points_hi=(
            "1. पानी की आपूर्ति: देखें कि बीसलपुर पाइपलाइन सक्रिय है या क्षेत्र टैंकर/बोरवेल पर निर्भर है।",
            "2. बारिश में जल निकासी: स्थानीय लोगों से जानें कि मानसून में सड़कों पर पानी तो नहीं भरता।",
            "3. सड़क की वास्तविक चौड़ाई: नक्शे पर दिखाई सड़क और मौके पर बनी सड़क का मिलान करें।",
            "4. रोजमर्रा की सुविधाएं: अस्पताल, स्कूल और मुख्य मार्ग तक वास्तविक समय मापें।",
            "5. बसावट का स्तर: देखें कि वहां अभी कितने परिवार रह रहे हैं।",
        ),
        takeaway_en="Infrastructure on paper matters far less than working water, drainage, and roads on the ground.",
        takeaway_hi="कागजी वादों से ज्यादा अहम जमीन पर मौजूद पानी, ड्रेनेज और सड़कों की हकीकत होती है।",
        hashtags="#JaipurSiteChecklist #CivicInfrastructure #JaipurRealEstate",
    ),
    EducationalTopic(
        topic_id="fsi_far_setback_explained",
        category="glossary",
        title_en="What Are FAR / FSI and Setbacks in Building Bye-Laws?",
        title_hi="बिल्डिंग नियमों में FAR / FSI और सेटबैक का क्या मतलब होता है?",
        key_points_en=(
            "FAR (Floor Area Ratio) or FSI limits how much total built-up floor area can be constructed relative to the plot's total size.",
            "Setbacks are mandatory open spaces left around the front, rear, and sides of a building for light, ventilation, and fire safety.",
            "Building above permitted FAR or encroaching on setbacks can lead to municipal penalties, sealing, or rejection of Completion/Occupancy Certificates.",
        ),
        key_points_hi=(
            "FAR (फ्लोर एरिया रेशियो) या FSI तय करता है कि प्लॉट के क्षेत्रफल के मुकाबले कुल कितना निर्माण किया जा सकता है।",
            "सेटबैक इमारत के चारों ओर छोड़ी जाने वाली अनिवार्य खुली जगह होती है, जो हवा-रोशनी और अग्नि सुरक्षा के लिए जरूरी है।",
            "तय FAR से अधिक या सेटबैक में निर्माण करने पर नगर निगम/JDA कार्रवाई और ऑक्यूपेंसी सर्टिफिकेट अटकने का खतरा रहता है।",
        ),
        takeaway_en="Always check whether a building has a valid Occupancy/Completion Certificate matching its sanctioned plan.",
        takeaway_hi="किसी भी तैयार इमारत में स्वीकृत नक्शे के अनुरूप कम्प्लीशन/ऑक्यूपेंसी सर्टिफिकेट की जांच जरूर करें।",
        hashtags="#BuildingByeLaws #FAR #UrbanPlanning #JaipurRealEstate",
    ),
    EducationalTopic(
        topic_id="mansarovar_extension_overview",
        category="locality",
        title_en="Locality Guide: Mansarovar & Mansarovar Extension Growth Factors",
        title_hi="एरिया गाइड: मानसरोवर और मानसरोवर एक्सटेंशन के प्रमुख पहलू",
        key_points_en=(
            "Mansarovar is one of Jaipur's largest planned residential neighborhoods with Metro connectivity (New Aatish Market / Mansarovar station) and strong retail corridors.",
            "Mansarovar Extension (along Muhana Mandi Road / New Sanganer Road) has grown rapidly with mid-segment group housing and plotted colonies.",
            "Buyers looking at extension pockets should carefully distinguish between JDA-approved sectors and unregularized colonies.",
        ),
        key_points_hi=(
            "मानसरोवर जयपुर की सबसे बड़ी सुनियोजित कॉलोनियों में से एक है, जहां मेट्रो कनेक्टिविटी और मजबूत स्थानीय बाजार उपलब्ध हैं।",
            "मानसरोवर एक्सटेंशन (मुहाना मंडी रोड/न्यू सांगानेर रोड बेल्ट) में पिछले वर्षों में आवासीय गतिविधि तेजी से बढ़ी है।",
            "एक्सटेंशन क्षेत्रों में JDA अप्रूव्ड सेक्टर और अनियमित कॉलोनियों के बीच फर्क करना बेहद जरूरी है।",
        ),
        takeaway_en="Established neighborhoods offer ready amenities, while extension belts require extra attention to colony approvals and approach roads.",
        takeaway_hi="पुराने मानसरोवर में तैयार सुविधाएं हैं, जबकि एक्सटेंशन में कॉलोनी अप्रूवल और मुख्य सड़क की चौड़ाई पर खास ध्यान दें।",
        hashtags="#Mansarovar #JaipurRealEstate #MetroConnectivity #CityWatch",
    ),
    EducationalTopic(
        topic_id="mutation_namantaran_explained",
        category="glossary",
        title_en="What Is Mutation (Namantaran) After Buying a Property?",
        title_hi="प्रॉपर्टी खरीदने के बाद 'नामान्तरण' (Mutation) क्या होता है?",
        key_points_en=(
            "Registering a Sale Deed at the Sub-Registrar office transfers legal title, while Mutation (Namantaran) updates your name in municipal/JDA/revenue records.",
            "Mutation updates who is responsible for property tax, urban development tax (UD Tax), and civic records.",
            "Skipping mutation after registration can cause complications when applying for building permissions or future resale.",
        ),
        key_points_hi=(
            "रजिस्ट्री होने से मालिकाना हक ट्रांसफर होता है, जबकि नामान्तरण (Mutation) से नगर निगम, JDA या राजस्व रिकॉर्ड में आपका नाम दर्ज होता है।",
            "नामान्तरण के बाद ही प्रॉपर्टी टैक्स/UD टैक्स और सरकारी रिकॉर्ड में नया मालिक अपडेट होता है।",
            "रजिस्ट्री के बाद नामान्तरण न कराने पर भविष्य में निर्माण अनुमति या रीसेल के समय दिक्कत आ सकती है।",
        ),
        takeaway_en="Treat Mutation (Namantaran) as the mandatory next step right after completing your Sale Deed registration.",
        takeaway_hi="प्रॉपर्टी रजिस्ट्री के तुरंत बाद JDA/नगर निगम/राजस्व रिकॉर्ड में नामान्तरण जरूर करवाएं।",
        hashtags="#Namantaran #Mutation #PropertyProcess #JaipurRealEstate",
    ),
    EducationalTopic(
        topic_id="carpet_loading_calculation_tip",
        category="buyer_guide",
        title_en="How to Calculate True Price per Sq. Ft. Using Carpet Area",
        title_hi="कार्पेट एरिया के आधार पर फ्लैट की असली कीमत प्रति वर्ग फुट कैसे निकालें?",
        key_points_en=(
            "Suppose Apartment A costs Rs. 60 Lakh for 1,200 sq. ft. Super Built-Up with 800 sq. ft. Carpet Area.",
            "While the headline rate looks like Rs. 5,000/sq. ft., the effective cost per usable Carpet sq. ft. is Rs. 7,500/sq. ft.",
            "Comparing two projects solely on Super Built-Up rate hides differences in wall thickness, balcony size, and common-area loading.",
        ),
        key_points_hi=(
            "मान लीजिए एक फ्लैट की कीमत ₹60 लाख है, सुपर बिल्ट-अप 1,200 वर्ग फुट है लेकिन वास्तविक कार्पेट एरिया 800 वर्ग फुट है।",
            "देखने में कीमत ₹5,000/वर्ग फुट लगती है, पर उपयोग योग्य कार्पेट एरिया के हिसाब से असली कीमत ₹7,500/वर्ग फुट बैठती है।",
            "केवल सुपर बिल्ट-अप रेट देखने से कॉमन एरिया लोडिंग का सही अंतर समझ नहीं आता।",
        ),
        takeaway_en="Always divide total apartment cost by RERA Carpet Area to make an apples-to-apples comparison.",
        takeaway_hi="दो प्रोजेक्ट्स की सही तुलना के लिए कुल कीमत को हमेशा RERA कार्पेट एरिया से भाग देकर देखें।",
        hashtags="#SmartBuyer #CarpetArea #RealEstateMath #Jaipur",
    ),
)


POLLS: tuple[PollTopic, ...] = (
    PollTopic(
        poll_id="poll_90b_meaning",
        question_en="Quick Quiz: In Rajasthan real estate, what does Section 90A/90B relate to?",
        question_hi="क्विज: राजस्थान रियल एस्टेट में धारा 90A/90B किससे संबंधित है?",
        options_en=(
            "Home loan interest subsidy",
            "Agricultural to non-agricultural land conversion",
            "Monthly society maintenance fee",
            "Property insurance policy",
        ),
        options_hi=(
            "होम लोन ब्याज सब्सिडी",
            "कृषि भूमि का गैर-कृषि रूपांतरण",
            "सोसायटी मेंटेनेंस शुल्क",
            "प्रॉपर्टी बीमा पॉलिसी",
        ),
        is_quiz=True,
        correct_option_id=1,
        explanation_en="Section 90A/90B under the Rajasthan Land Revenue Act governs legal conversion of agricultural land for urban/residential development.",
        explanation_hi="राजस्थान भू-राजस्व अधिनियम की धारा 90A/90B कृषि भूमि के वैध गैर-कृषि रूपांतरण से जुड़ी है।",
    ),
    PollTopic(
        poll_id="poll_jaipur_corridor_watch",
        question_en="Which Jaipur corridor are you tracking most closely for urban growth in 2026–2027?",
        question_hi="2026–2027 में विकास के लिए आप जयपुर के किस कॉरिडोर पर सबसे ज्यादा नजर रख रहे हैं?",
        options_en=(
            "Jagatpura / Tonk Road",
            "Ajmer Road / Mahindra SEZ belt",
            "Vaishali Nagar West / Sirsi Road",
            "Sikar Road / Ring Road belt",
        ),
        options_hi=(
            "जगतपुरा / टोंक रोड",
            "अजमेर रोड / महिंद्रा SEZ बेल्ट",
            "वैशाली नगर वेस्ट / सिरसी रोड",
            "सीकर रोड / रिंग रोड बेल्ट",
        ),
    ),
    PollTopic(
        poll_id="poll_carpet_vs_super",
        question_en="Quick Quiz: Under RERA rules, which area metric represents the actual usable space inside your walls?",
        question_hi="क्विज: RERA नियमों के तहत दीवारों के अंदर की वास्तविक उपयोग योग्य जगह को क्या कहते हैं?",
        options_en=(
            "Super Built-Up Area",
            "Carpet Area",
            "FAR Area",
            "Setback Area",
        ),
        options_hi=(
            "सुपर बिल्ट-अप एरिया",
            "कार्पेट एरिया",
            "FAR एरिया",
            "सेटबैक एरिया",
        ),
        is_quiz=True,
        correct_option_id=1,
        explanation_en="Carpet Area is the net usable floor area of an apartment excluding external walls, common areas, and open terraces.",
        explanation_hi="कार्पेट एरिया फ्लैट के अंदर का वास्तविक उपयोग योग्य क्षेत्र होता है।",
    ),
    PollTopic(
        poll_id="poll_next_topic_vote",
        question_en="What Jaipur real estate educational topic should we cover in more detail next?",
        question_hi="आप आगे जयपुर रियल एस्टेट के किस विषय पर विस्तार से जानकारी चाहते हैं?",
        options_en=(
            "JDA vs. Society vs. RHB rules",
            "Jaipur Metro & Ring Road updates",
            "Legal document verification checklist",
            "Locality-by-locality civic guides",
        ),
        options_hi=(
            "JDA, सोसायटी और RHB नियमों में अंतर",
            "जयपुर मेट्रो और रिंग रोड अपडेट्स",
            "प्रॉपर्टी डॉक्यूमेंट जांच चेकलिस्ट",
            "अलग-अलग इलाकों की सुविधा गाइड",
        ),
    ),
    PollTopic(
        poll_id="poll_gpa_validity",
        question_en="Quick Quiz: Does an unregistered notarized agreement alone transfer legal ownership of a plot?",
        question_hi="क्विज: क्या केवल नोटरी एग्रीमेंट से प्लॉट का कानूनी मालिकाना हक ट्रांसफर हो जाता है?",
        options_en=(
            "Yes, always",
            "No, a registered Sale Deed is required",
            "Only for plots under 100 sq. yards",
            "Only with two witnesses",
        ),
        options_hi=(
            "हां, हमेशा",
            "नहीं, पंजीकृत सेल डीड (रजिस्ट्री) जरूरी है",
            "सिर्फ 100 गज से छोटे प्लॉट में",
            "सिर्फ दो गवाह होने पर",
        ),
        is_quiz=True,
        correct_option_id=1,
        explanation_en="Legal title to immovable property transfers only via a properly stamped and registered Sale Deed.",
        explanation_hi="अचल संपत्ति का वैध स्वामित्व केवल पंजीकृत सेल डीड से ही ट्रांसफर होता है।",
    ),
)
