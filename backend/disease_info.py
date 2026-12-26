"""Domain knowledge and clinical guidance for the 10 supported crop leaf classes."""

DISEASE_CATALOG: dict[str, dict] = {
    "Apple___Apple_scab": {
        "crop": "Apple",
        "condition": "Apple Scab",
        "is_healthy": False,
        "pathogen": "Venturia inaequalis (Fungus)",
        "severity": "Moderate to High",
        "summary": (
            "A widespread fungal disease of apple trees that causes olive-green to dark "
            "velvety lesions on leaves and fruit, leading to premature defoliation and "
            "reduced fruit quality."
        ),
        "symptoms": [
            "Olive-green to brown velvety spots on upper and lower leaf surfaces",
            "Leaves may curl, yellow, and drop prematurely in severe infections",
            "Dark, corky scabby lesions appearing on developing fruit",
        ],
        "treatment": [
            "Apply protectant or systemic fungicides (e.g., captan or myclobutanil) starting at green tip",
            "Prune dense canopy branches to improve airflow and speed up leaf drying",
            "Remove heavily infected leaves and fallen debris from around the tree base",
        ],
        "prevention": [
            "Rake and destroy fallen autumn leaves where the fungus overwinters",
            "Plant scab-resistant apple cultivars when establishing new orchards",
            "Avoid overhead irrigation; water at the root zone in the morning",
        ],
    },
    "Apple___Black_rot": {
        "crop": "Apple",
        "condition": "Black Rot",
        "is_healthy": False,
        "pathogen": "Botryosphaeria obtusa (Fungus)",
        "severity": "High",
        "summary": (
            "A fungal infection affecting apple foliage, bark, and fruit. On leaves it "
            "produces characteristic 'frogeye' spots with purple margins and tan centers."
        ),
        "symptoms": [
            "Small purple flecks that enlarge into tan-centered circular spots ('frogeye leaf spot')",
            "Yellowing and early leaf drop on heavily affected branches",
            "Sunken reddish-brown cankers on twigs and firm dark rot on fruit",
        ],
        "treatment": [
            "Prune out dead wood, mummified fruit, and twig cankers during dry weather",
            "Apply recommended orchard fungicides during bloom through early cover sprays",
            "Sanitize pruning tools between cuts with 70% isopropyl alcohol or diluted bleach",
        ],
        "prevention": [
            "Remove mummified apples hanging on trees or lying on the orchard floor",
            "Maintain tree vigor through balanced fertilization and proper watering",
            "Protect bark from mechanical injury and winter sunscald",
        ],
    },
    "Apple___Cedar_apple_rust": {
        "crop": "Apple",
        "condition": "Cedar Apple Rust",
        "is_healthy": False,
        "pathogen": "Gymnosporangium juniperi-virginianae (Fungus)",
        "severity": "Moderate",
        "summary": (
            "A heteroecious rust fungus requiring both apple/crabapple and eastern red "
            "cedar (juniper) hosts to complete its life cycle."
        ),
        "symptoms": [
            "Bright yellow-orange spots on the upper surface of leaves, often with a red border",
            "Tiny black fungal fruiting bodies visible inside orange lesions",
            "Raised cup-like spore structures (aecia) on the underside of leaves",
        ],
        "treatment": [
            "Apply rust-targeted fungicides from pink bud through petal fall when galls are active",
            "Remove nearby cedar galls in late winter before orange gelatinous tendrils emerge",
            "Pick off isolated symptomatic leaves in small home gardens to limit canopy stress",
        ],
        "prevention": [
            "Avoid planting apples within several hundred meters of eastern red cedars if possible",
            "Choose rust-resistant apple varieties (e.g., Liberty, Freedom, Redfree)",
            "Monitor nearby junipers in spring for brown galls swelling after rain",
        ],
    },
    "Apple___healthy": {
        "crop": "Apple",
        "condition": "Healthy",
        "is_healthy": True,
        "pathogen": "None detected",
        "severity": "None",
        "summary": (
            "The apple leaf appears healthy with uniform green coloration and no visible "
            "signs of fungal lesions, rust pustules, or necrotic spots."
        ),
        "symptoms": [
            "Uniform healthy green lamina without chlorosis or spots",
            "Intact leaf margins and normal venation",
            "No visible fungal spores, powdery coating, or curling",
        ],
        "treatment": [
            "No chemical or curative intervention needed",
            "Continue routine visual scouting every 1–2 weeks during the growing season",
        ],
        "prevention": [
            "Maintain regular pruning for good air circulation and sunlight penetration",
            "Keep soil mulched and irrigated consistently at the base",
            "Follow standard seasonal orchard sanitation after leaf fall",
        ],
    },
    "Potato___Early_blight": {
        "crop": "Potato",
        "condition": "Early Blight",
        "is_healthy": False,
        "pathogen": "Alternaria solani (Fungus)",
        "severity": "Moderate",
        "summary": (
            "A common fungal disease of potatoes favored by warm, humid conditions and "
            "plant stress, forming dark concentric 'bull's-eye' rings on older foliage first."
        ),
        "symptoms": [
            "Dark brown to black spots with concentric target-like rings on lower, older leaves",
            "Yellow halo surrounding expanding lesions",
            "Coalescing spots causing leaf senescence and premature vine dieback",
        ],
        "treatment": [
            "Apply protectant fungicides (chlorothalonil, mancozeb, or copper-based sprays) as labeled",
            "Remove severely blighted lower leaves to reduce spore load",
            "Ensure adequate nitrogen and potassium nutrition to help plants resist progression",
        ],
        "prevention": [
            "Practice a 2–3 year crop rotation away from solanaceous crops (potato, tomato)",
            "Use certified disease-free seed tubers and avoid working in wet foliage",
            "Water at soil level early in the day so leaves dry quickly",
        ],
    },
    "Potato___Late_blight": {
        "crop": "Potato",
        "condition": "Late Blight",
        "is_healthy": False,
        "pathogen": "Phytophthora infestans (Oomycete)",
        "severity": "Critical",
        "summary": (
            "A rapidly spreading, destructive water-mold disease favored by cool, wet weather "
            "that can defoliate entire potato fields within days and rot tubers in storage."
        ),
        "symptoms": [
            "Irregular pale-green to dark water-soaked blotches on leaf tips and margins",
            "White cottony mold ring visible on the underside of leaves in humid mornings",
            "Rapid blackening, collapse of stems, and foul-smelling tuber rot",
        ],
        "treatment": [
            "Act immediately: apply late-blight-specific oomycete fungicides per local guidelines",
            "Destroy and bag (do not compost) severely infected plants to protect neighboring crops",
            "Hill soil well over tubers and wait until vines are fully dead before harvesting",
        ],
        "prevention": [
            "Plant certified disease-free seed tubers and destroy volunteer potato/tomato plants",
            "Eliminate cull piles where Phytophthora survives between seasons",
            "Monitor local blight weather forecasts and avoid prolonged leaf wetness",
        ],
    },
    "Potato___healthy": {
        "crop": "Potato",
        "condition": "Healthy",
        "is_healthy": True,
        "pathogen": "None detected",
        "severity": "None",
        "summary": (
            "The potato foliage shows healthy green tissue with no concentric blight rings, "
            "water-soaked lesions, or downy sporulation."
        ),
        "symptoms": [
            "Vibrant, even green leaf color across leaflets",
            "Crisp leaf edges without water-soaked margins or wilting",
            "No necrotic lesions or white underside mold",
        ],
        "treatment": [
            "No disease treatment required",
            "Continue routine scouting, especially after cool, rainy periods",
        ],
        "prevention": [
            "Maintain proper hilling to shield developing tubers from light and spores",
            "Use drip or furrow irrigation instead of overhead sprinklers",
            "Rotate crops each season to prevent soil-borne pathogen buildup",
        ],
    },
    "Tomato___Early_blight": {
        "crop": "Tomato",
        "condition": "Early Blight",
        "is_healthy": False,
        "pathogen": "Alternaria solani / Alternaria tomatophila (Fungus)",
        "severity": "Moderate",
        "summary": (
            "A widespread foliar fungal disease of tomatoes starting on older bottom leaves "
            "with classic target-ring spots, gradually moving up the canopy."
        ),
        "symptoms": [
            "Brown-black circular lesions with concentric rings ('target spots') on lower leaves",
            "Chlorotic yellow margins around spots that cause leaves to turn yellow and drop",
            "Dark sunken lesions on stems (collar rot) or near the fruit calyx",
        ],
        "treatment": [
            "Prune off infected lower leaves up to the first flower cluster and dispose in trash",
            "Apply copper, chlorothalonil, or bio-fungicide sprays at 7–10 day intervals if needed",
            "Mulch under plants to stop soil spores from splashing onto leaves",
        ],
        "prevention": [
            "Stake or cage tomato plants to keep foliage off the soil and improve airflow",
            "Water at the base using drip lines and avoid wetting leaves late in the day",
            "Rotate tomatoes out of the same bed for at least 2–3 years",
        ],
    },
    "Tomato___Late_blight": {
        "crop": "Tomato",
        "condition": "Late Blight",
        "is_healthy": False,
        "pathogen": "Phytophthora infestans (Oomycete)",
        "severity": "Critical",
        "summary": (
            "An aggressive oomycete disease thriving in cool, moist weather that rapidly "
            "causes dark greasy blotches on tomato leaves, stems, and green fruit."
        ),
        "symptoms": [
            "Large, irregular greenish-black water-soaked patches on leaves",
            "Silvery-white fuzzy growth along lesion edges on leaf undersides during high humidity",
            "Dark brown firm blotches on stems and developing green tomatoes",
        ],
        "treatment": [
            "Remove and bag infected foliage or whole plants immediately if infection is localized",
            "Apply targeted protectant fungicides promptly during high-risk cool, wet weather",
            "Do not compost infected tomato vines as spores can spread to nearby gardens",
        ],
        "prevention": [
            "Space plants generously and prune suckers for rapid canopy drying",
            "Inspect nursery transplants carefully before planting",
            "Keep potato and tomato plantings separated and monitor regional blight alerts",
        ],
    },
    "Tomato___healthy": {
        "crop": "Tomato",
        "condition": "Healthy",
        "is_healthy": True,
        "pathogen": "None detected",
        "severity": "None",
        "summary": (
            "The tomato leaf is healthy with strong green pigmentation and no signs of "
            "early blight target rings or late blight water-soaked necrosis."
        ),
        "symptoms": [
            "Deep, uniform green leaf surface with healthy trichomes",
            "No concentric lesions, yellowing halos, or greasy blotches",
            "Firm, turgid leaf structure",
        ],
        "treatment": [
            "No fungicide or curative treatment needed",
            "Keep monitoring lower foliage weekly for early signs of stress or spotting",
        ],
        "prevention": [
            "Apply organic mulch around the stem base to prevent soil splash",
            "Water consistently at soil level to avoid blossom-end rot and foliar moisture",
            "Support plants with stakes or trellises for good airflow",
        ],
    },
    "Blueberry___healthy": {
        "crop": "Blueberry",
        "condition": "Healthy",
        "is_healthy": True,
        "pathogen": "None detected",
        "severity": "None",
        "summary": "Healthy blueberry foliage with uniform green coloration and no visible spotting, scorch, or mildew.",
        "symptoms": ["Uniform green leaf blade", "No necrotic margins or fungal coating"],
        "treatment": ["No treatment required", "Continue routine irrigation and acidic soil pH monitoring"],
        "prevention": ["Maintain soil pH 4.5–5.5", "Mulch with pine bark to conserve root moisture"],
    },
    "Cherry_(including_sour)___Powdery_mildew": {
        "crop": "Cherry",
        "condition": "Powdery Mildew",
        "is_healthy": False,
        "pathogen": "Podosphaera clandestina (Fungus)",
        "severity": "Moderate",
        "summary": "Fungal infection producing white powdery patches on young cherry leaves and shoots, causing leaf curling and stunted growth.",
        "symptoms": ["White powdery fungal growth on leaf undersides and upper surfaces", "Upward curling and distortion of young leaves"],
        "treatment": ["Apply sulfur or potassium bicarbonate / registered fungicide at first sign", "Prune infected shoot tips to reduce inoculum"],
        "prevention": ["Prune canopy for sunlight and airflow", "Avoid excessive late-season nitrogen fertilization"],
    },
    "Cherry_(including_sour)___healthy": {
        "crop": "Cherry",
        "condition": "Healthy",
        "is_healthy": True,
        "pathogen": "None detected",
        "severity": "None",
        "summary": "Healthy cherry foliage with smooth, unblemished green leaves.",
        "symptoms": ["Glossy green foliage", "No powdery patches or leaf curl"],
        "treatment": ["No treatment required"],
        "prevention": ["Maintain good orchard airflow and balanced nutrition"],
    },
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": {
        "crop": "Corn (Maize)",
        "condition": "Gray Leaf Spot",
        "is_healthy": False,
        "pathogen": "Cercospora zeae-maydis (Fungus)",
        "severity": "High",
        "summary": "Fungal foliar disease causing rectangular, tan-to-gray lesions restricted by leaf veins, reducing photosynthetic area.",
        "symptoms": ["Long, narrow rectangular lesions bounded by parallel leaf veins", "Grayish-tan necrotic tissue that coalesces in humid weather"],
        "treatment": ["Apply strobilurin or triazole fungicides at tasseling if disease reaches ear leaf", "Monitor lower canopy humidity"],
        "prevention": ["Plant resistant corn hybrids", "Rotate away from continuous corn and manage crop residue"],
    },
    "Corn_(maize)___Common_rust_": {
        "crop": "Corn (Maize)",
        "condition": "Common Rust",
        "is_healthy": False,
        "pathogen": "Puccinia sorghi (Fungus)",
        "severity": "Moderate",
        "summary": "Fungal rust producing brick-red to cinnamon-brown pustules scattered across both upper and lower corn leaf surfaces.",
        "symptoms": ["Elongated cinnamon-brown pustules (uredinia) on both leaf surfaces", "Pustules rupture the epidermis and release powdery spores"],
        "treatment": ["Fungicide application is rarely needed unless infection is severe on susceptible sweet corn", "Scout early during cool, humid periods"],
        "prevention": ["Select rust-resistant corn hybrids", "Plant early to avoid peak windborne spore arrival"],
    },
    "Corn_(maize)___Northern_Leaf_Blight": {
        "crop": "Corn (Maize)",
        "condition": "Northern Leaf Blight",
        "is_healthy": False,
        "pathogen": "Exserohilum turcicum (Fungus)",
        "severity": "High",
        "summary": "Fungal blight characterized by large, cigar-shaped grayish-green to tan lesions on corn leaves.",
        "symptoms": ["Elliptical, cigar-shaped lesions 2.5–15 cm long", "Dark olive-gray sporulation in lesion centers during wet weather"],
        "treatment": ["Apply foliar fungicide between VT and R2 growth stages if lesions threaten upper leaves", "Evaluate hybrid resistance"],
        "prevention": ["Use resistant hybrids", "Rotate crops and till or decompose infected corn residue"],
    },
    "Corn_(maize)___healthy": {
        "crop": "Corn (Maize)",
        "condition": "Healthy",
        "is_healthy": True,
        "pathogen": "None detected",
        "severity": "None",
        "summary": "Healthy maize leaf with vibrant green tissue and intact parallel venation.",
        "symptoms": ["Uniform deep green blade", "No rust pustules or cigar-shaped lesions"],
        "treatment": ["No treatment required"],
        "prevention": ["Maintain balanced nitrogen and potassium levels"],
    },
    "Grape___Black_rot": {
        "crop": "Grape",
        "condition": "Black Rot",
        "is_healthy": False,
        "pathogen": "Guignardia bidwellii (Fungus)",
        "severity": "High",
        "summary": "Destructive fungal disease of grapevines causing tan circular leaf spots with dark borders and black pycnidia, plus mummified berries.",
        "symptoms": ["Reddish-brown circular leaf lesions with dark margins", "Tiny black fungal fruiting bodies arranged in rings inside spots"],
        "treatment": ["Apply protectant fungicides from bud break through veraison", "Remove mummified berries and infected canes"],
        "prevention": ["Open canopy training for rapid drying", "Sanitize vineyard floor of mummies before spring"],
    },
    "Grape___Esca_(Black_Measles)": {
        "crop": "Grape",
        "condition": "Esca (Black Measles)",
        "is_healthy": False,
        "pathogen": "Phaeomoniella & Phaeoacremonium spp. (Fungal trunk complex)",
        "severity": "High",
        "summary": "Vascular trunk disease complex causing 'tiger-stripe' interveinal chlorosis and necrosis on grape leaves.",
        "symptoms": ["Interveinal yellow or red-brown 'tiger-stripe' banding on leaves", "Dark spotting on berries and internal wood streaking"],
        "treatment": ["Prune out dead cordons well below symptomatic wood", "Protect large pruning wounds with wound sealant"],
        "prevention": ["Prune during dry weather", "Avoid large unnecessary pruning cuts on mature vines"],
    },
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": {
        "crop": "Grape",
        "condition": "Leaf Blight (Isariopsis)",
        "is_healthy": False,
        "pathogen": "Pseudocercospora vitis (Fungus)",
        "severity": "Moderate",
        "summary": "Late-season fungal leaf spot causing irregular dark brown to reddish lesions and premature defoliation.",
        "symptoms": ["Irregular dark brown spots with yellow halos on older leaves", "Lesions coalesce and cause premature leaf drop"],
        "treatment": ["Apply copper or broad-spectrum vineyard fungicide if defoliation threatens fruit ripening", "Remove fallen leaves"],
        "prevention": ["Maintain open canopy airflow", "Avoid overhead irrigation late in the day"],
    },
    "Grape___healthy": {
        "crop": "Grape",
        "condition": "Healthy",
        "is_healthy": True,
        "pathogen": "None detected",
        "severity": "None",
        "summary": "Healthy grapevine leaf with clean green lamina and no necrotic spots or tiger-striping.",
        "symptoms": ["Uniform green leaf surface", "Intact lobed margins"],
        "treatment": ["No treatment required"],
        "prevention": ["Continue standard canopy management and scouting"],
    },
    "Orange___Haunglongbing_(Citrus_greening)": {
        "crop": "Orange",
        "condition": "Huanglongbing (Citrus Greening)",
        "is_healthy": False,
        "pathogen": "Candidatus Liberibacter asiaticus (Bacterium)",
        "severity": "Critical",
        "summary": "Severe bacterial vascular disease vectored by the Asian citrus psyllid, causing asymmetrical blotchy mottling on citrus leaves.",
        "symptoms": ["Asymmetrical blotchy yellow mottling across leaf veins", "Stunted shoots, twig dieback, and misshapen bitter fruit"],
        "treatment": ["No cure exists; manage Asian citrus psyllid vectors immediately", "Remove and destroy confirmed infected trees to protect nearby groves"],
        "prevention": ["Plant certified disease-free nursery stock", "Control psyllid populations with integrated pest management"],
    },
    "Peach___Bacterial_spot": {
        "crop": "Peach",
        "condition": "Bacterial Spot",
        "is_healthy": False,
        "pathogen": "Xanthomonas arboricola pv. pruni (Bacterium)",
        "severity": "Moderate to High",
        "summary": "Bacterial disease causing angular water-soaked spots on peach leaves that turn purple-brown and drop out ('shot-hole').",
        "symptoms": ["Angular water-soaked spots that turn dark purple-brown", "Necrotic centers drop out leaving shot-hole perforations"],
        "treatment": ["Apply copper bactericides at dormancy and early leaf emergence", "Avoid high-pressure overhead watering"],
        "prevention": ["Plant resistant peach cultivars", "Maintain balanced tree nutrition and windbreaks"],
    },
    "Peach___healthy": {
        "crop": "Peach",
        "condition": "Healthy",
        "is_healthy": True,
        "pathogen": "None detected",
        "severity": "None",
        "summary": "Healthy peach foliage with long, lance-shaped green leaves free of shot-hole lesions.",
        "symptoms": ["Clean lance-shaped green leaves", "No angular spots or yellowing"],
        "treatment": ["No treatment required"],
        "prevention": ["Prune annually for open-center airflow"],
    },
    "Pepper,_bell___Bacterial_spot": {
        "crop": "Bell Pepper",
        "condition": "Bacterial Spot",
        "is_healthy": False,
        "pathogen": "Xanthomonas euvesicatoria (Bacterium)",
        "severity": "High",
        "summary": "Bacterial infection producing small water-soaked leaf spots that turn dark brown with yellow halos, leading to defoliation.",
        "symptoms": ["Small water-soaked spots that become dark brown and slightly raised", "Yellowing and premature leaf drop"],
        "treatment": ["Apply copper + mancozeb sprays preventatively in warm wet weather", "Remove severely affected plants"],
        "prevention": ["Use pathogen-free seed and transplants", "Rotate out of solanaceous crops for 2–3 years"],
    },
    "Pepper,_bell___healthy": {
        "crop": "Bell Pepper",
        "condition": "Healthy",
        "is_healthy": True,
        "pathogen": "None detected",
        "severity": "None",
        "summary": "Healthy bell pepper leaf with glossy green tissue and no bacterial lesions.",
        "symptoms": ["Smooth, glossy green leaves", "No water-soaked or necrotic spots"],
        "treatment": ["No treatment required"],
        "prevention": ["Water at the base and avoid handling wet foliage"],
    },
    "Raspberry___healthy": {
        "crop": "Raspberry",
        "condition": "Healthy",
        "is_healthy": True,
        "pathogen": "None detected",
        "severity": "None",
        "summary": "Healthy raspberry leaf with crisp serrated margins and uniform green color.",
        "symptoms": ["Uniform green compound leaves", "No rust or mosaic mottling"],
        "treatment": ["No treatment required"],
        "prevention": ["Thin floricanes after harvest for airflow"],
    },
    "Soybean___healthy": {
        "crop": "Soybean",
        "condition": "Healthy",
        "is_healthy": True,
        "pathogen": "None detected",
        "severity": "None",
        "summary": "Healthy soybean trifoliate leaf with even green coloration and no foliar lesions.",
        "symptoms": ["Uniform green leaf surface", "No pustules, frog-eye spots, or chlorosis"],
        "treatment": ["No treatment required"],
        "prevention": ["Maintain crop rotation and balanced soil fertility"],
    },
    "Squash___Powdery_mildew": {
        "crop": "Squash",
        "condition": "Powdery Mildew",
        "is_healthy": False,
        "pathogen": "Podosphaera xanthii (Fungus)",
        "severity": "Moderate",
        "summary": "Common cucurbit fungal disease forming white, talcum-like powdery colonies on both sides of squash leaves.",
        "symptoms": ["White powdery spots on upper and lower leaf surfaces", "Leaves turn yellow, dry out, and senesce early"],
        "treatment": ["Apply sulfur, neem oil, or potassium bicarbonate at first detection", "Remove heavily coated older leaves"],
        "prevention": ["Plant powdery-mildew-resistant squash varieties", "Space vines for full sun and air circulation"],
    },
    "Strawberry___Leaf_scorch": {
        "crop": "Strawberry",
        "condition": "Leaf Scorch",
        "is_healthy": False,
        "pathogen": "Diplocarpon earliana (Fungus)",
        "severity": "Moderate",
        "summary": "Fungal disease causing numerous small purplish-red spots that merge, giving strawberry foliage a scorched appearance.",
        "symptoms": ["Small dark purple blotches without white centers", "Leaf margins turn reddish-brown and curl upward"],
        "treatment": ["Remove and destroy infected leaves after harvest", "Apply labeled strawberry fungicides during wet spring weather"],
        "prevention": ["Use drip irrigation instead of overhead sprinklers", "Renovate beds and plant resistant cultivars"],
    },
    "Strawberry___healthy": {
        "crop": "Strawberry",
        "condition": "Healthy",
        "is_healthy": True,
        "pathogen": "None detected",
        "severity": "None",
        "summary": "Healthy strawberry trifoliate foliage with vibrant green leaflets and no purple scorch blotches.",
        "symptoms": ["Clean green leaflets", "No purple spotting or marginal scorching"],
        "treatment": ["No treatment required"],
        "prevention": ["Mulch with clean straw and use drip irrigation"],
    },
    "Tomato___Bacterial_spot": {
        "crop": "Tomato",
        "condition": "Bacterial Spot",
        "is_healthy": False,
        "pathogen": "Xanthomonas perforans / gardneri (Bacterium)",
        "severity": "High",
        "summary": "Bacterial disease causing small, dark, greasy-looking spots on tomato leaves and raised scabby spots on fruit.",
        "symptoms": ["Small dark brown-black circular spots with yellow halos", "Leaves turn yellow and drop in severe outbreaks"],
        "treatment": ["Apply fixed copper bactericide early", "Avoid working in wet tomato rows"],
        "prevention": ["Use hot-water-treated seed and clean transplants", "Rotate away from tomatoes and peppers"],
    },
    "Tomato___Leaf_Mold": {
        "crop": "Tomato",
        "condition": "Leaf Mold",
        "is_healthy": False,
        "pathogen": "Passalora fulva (Fungus)",
        "severity": "Moderate to High",
        "summary": "Humidity-driven fungal disease common in greenhouses, producing pale green/yellow upper spots and olive-velvet mold underneath.",
        "symptoms": ["Pale yellow spots on upper leaf surface", "Olive-green to brown velvety spore masses on leaf undersides"],
        "treatment": ["Lower greenhouse humidity below 85% and increase ventilation", "Apply targeted fungicide if spread continues"],
        "prevention": ["Space plants and prune lower leaves", "Choose leaf-mold-resistant tomato varieties"],
    },
    "Tomato___Septoria_leaf_spot": {
        "crop": "Tomato",
        "condition": "Septoria Leaf Spot",
        "is_healthy": False,
        "pathogen": "Septoria lycopersici (Fungus)",
        "severity": "High",
        "summary": "Fungal foliar disease starting on lower tomato leaves with numerous small circular spots having dark borders and gray centers.",
        "symptoms": ["Small circular spots (2–3 mm) with dark margins and tan/gray centers", "Tiny black pycnidia visible in spot centers"],
        "treatment": ["Prune infected lower leaves and apply copper or chlorothalonil fungicide", "Mulch soil to stop splash dispersal"],
        "prevention": ["Stake plants and water at the base", "Remove all tomato debris at season end"],
    },
    "Tomato___Spider_mites Two-spotted_spider_mite": {
        "crop": "Tomato",
        "condition": "Two-Spotted Spider Mite",
        "is_healthy": False,
        "pathogen": "Tetranychus urticae (Arachnid Pest)",
        "severity": "Moderate to High",
        "summary": "Sap-feeding mite infestation thriving in hot, dry conditions, causing fine yellow stippling and delicate webbing on leaves.",
        "symptoms": ["Fine pale yellow or bronze stippling on upper leaf surfaces", "Fine silk webbing on undersides and growing tips"],
        "treatment": ["Spray insecticidal soap, horticultural oil, or miticide targeting leaf undersides", "Release predatory mites (Phytoseiulus persimilis)"],
        "prevention": ["Avoid drought stress and dusty conditions", "Preserve beneficial predatory insects"],
    },
    "Tomato___Target_Spot": {
        "crop": "Tomato",
        "condition": "Target Spot",
        "is_healthy": False,
        "pathogen": "Corynespora cassiicola (Fungus)",
        "severity": "Moderate to High",
        "summary": "Fungal disease producing brown necrotic lesions with faint concentric rings ('target' pattern) on tomato leaves and fruit.",
        "symptoms": ["Brown circular lesions with concentric rings and yellow halos", "Rapid yellowing and defoliation of lower canopy"],
        "treatment": ["Apply protectant fungicides at first symptom", "Improve canopy airflow by pruning suckers"],
        "prevention": ["Avoid overhead irrigation", "Rotate crops and sanitize greenhouse structures"],
    },
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "crop": "Tomato",
        "condition": "Yellow Leaf Curl Virus (TYLCV)",
        "is_healthy": False,
        "pathogen": "Begomovirus (Vectored by Silverleaf Whitefly)",
        "severity": "Critical",
        "summary": "Viral disease transmitted by whiteflies, causing severe stunting, upward leaf cupping, and yellowing of leaf margins.",
        "symptoms": ["Upward curling and cupping of young leaves", "Yellowing along leaf margins and severely stunted plant growth"],
        "treatment": ["No cure for infected plants; rogue and bag symptomatic plants early", "Control whitefly vectors with yellow sticky traps and insecticides"],
        "prevention": ["Plant TYLCV-resistant tomato hybrids", "Use fine insect-exclusion netting in nurseries"],
    },
    "Tomato___Tomato_mosaic_virus": {
        "crop": "Tomato",
        "condition": "Tomato Mosaic Virus (ToMV)",
        "is_healthy": False,
        "pathogen": "Tobamovirus (Mechanical & Seed-borne Virus)",
        "severity": "High",
        "summary": "Highly stable mechanical virus causing light-and-dark green mottling, fern-like leaf distortion, and reduced yield.",
        "symptoms": ["Light and dark green mosaic mottling on leaves", "Narrow, distorted, or fern-like leaflets"],
        "treatment": ["Remove infected plants to prevent mechanical spread", "Wash hands and sanitize tools with 10% skim milk or TSP solution"],
        "prevention": ["Use certified virus-free seed and resistant cultivars", "Avoid tobacco products near tomato plants"],
    },
}


def format_class_entry(label: str, probability: float | None = None) -> dict:
    """Return enriched metadata for a model class label."""
    info = DISEASE_CATALOG.get(label)
    if info is None:
        parts = label.split("___")
        crop = parts[0].replace("_", " ") if parts else "Unknown"
        condition = parts[1].replace("_", " ") if len(parts) > 1 else label
        info = {
            "crop": crop,
            "condition": condition,
            "is_healthy": "healthy" in label.lower(),
            "pathogen": "Unknown",
            "severity": "Unknown",
            "summary": "No clinical summary available for this class.",
            "symptoms": [],
            "treatment": [],
            "prevention": [],
        }

    entry = {"label": label, **info}
    if probability is not None:
        entry["confidence"] = probability
    return entry

