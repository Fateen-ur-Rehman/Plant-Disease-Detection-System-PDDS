"""Built-in offline plant pathology & care guide for all 15 supported classes."""

from __future__ import annotations

from typing import Any

DISEASE_GUIDE = {
    "Bacterial Spot": {
        "summary": "A bacterial infection (Xanthomonas spp.) causing water-soaked lesions that turn dark brown or black with yellow halos.",
        "symptoms": [
            "Small dark, greasy or water-soaked spots on leaves and fruit",
            "Yellow halos surrounding older lesions",
            "Leaf yellowing, curling, and premature leaf drop",
        ],
        "treatment": [
            "Remove and destroy heavily infected leaves (do not compost them).",
            "Apply a copper-based bactericide (e.g., copper hydroxide or fixed copper) following label directions.",
            "Avoid overhead watering so bacteria do not splash to healthy foliage.",
        ],
        "protection": [
            "Use certified disease-free seeds and transplants.",
            "Rotate crops with non-solanaceous plants for 2-3 years.",
            "Sanitize pruning tools and stakes between plants.",
        ],
        "important_notes": [
            "Bacterial spot spreads rapidly in warm, wet, humid weather.",
            "Do not work around plants when foliage is wet.",
        ],
    },
    "Early Blight": {
        "summary": "A fungal disease (Alternaria solani) characterized by concentric target-ring brown spots starting on older lower leaves.",
        "symptoms": [
            "Dark brown spots with concentric rings (bull's-eye pattern)",
            "Yellowing tissue around lesions on older lower leaves",
            "Premature defoliation exposing fruit to sunscald",
        ],
        "treatment": [
            "Prune affected lower leaves promptly to slow spore spread.",
            "Apply protective fungicides containing chlorothalonil, mancozeb, or copper.",
            "Mulch the soil surface to block fungal spores from splashing onto leaves.",
        ],
        "protection": [
            "Space plants properly for strong airflow.",
            "Water at the base using drip irrigation early in the day.",
            "Rotate potato and tomato crops every 2-3 years.",
        ],
        "important_notes": [
            "Maintain balanced fertilization—stressed or nitrogen-deficient plants are more susceptible.",
        ],
    },
    "Late Blight": {
        "summary": "An aggressive oomycete disease (Phytophthora infestans) capable of destroying foliage and tubers or fruit rapidly in cool, wet weather.",
        "symptoms": [
            "Large, irregular pale-green to dark brown water-soaked patches on leaves",
            "White fuzzy mold growth on the underside of leaves in humid weather",
            "Rapid stem blackening and firm brown rot on fruit or tubers",
        ],
        "treatment": [
            "Isolate and remove infected plants immediately to protect nearby crops.",
            "Apply targeted oomycete fungicides (e.g., copper or labeled blight fungicides) preventively to healthy neighbors.",
            "Do not leave infected debris or tubers in the field.",
        ],
        "protection": [
            "Plant resistant varieties when available.",
            "Avoid dense canopies and overhead evening irrigation.",
            "Inspect nearby tomato and potato plants daily during cool rainy spells.",
        ],
        "important_notes": [
            "High urgency: Late blight spreads rapidly via windborne spores over long distances.",
        ],
    },
    "Leaf Mold": {
        "summary": "A fungal infection (Passalora fulva) common in greenhouses and high-humidity environments.",
        "symptoms": [
            "Pale green or yellowish spots on upper leaf surfaces",
            "Olive-green to grayish-purple velvety mold on leaf undersides",
            "Leaves eventually curl, wither, and drop",
        ],
        "treatment": [
            "Lower humidity immediately by increasing ventilation and plant spacing.",
            "Remove severely affected leaves and apply a recommended fungicide.",
        ],
        "protection": [
            "Keep greenhouse relative humidity below 85%.",
            "Water at soil level in the morning.",
            "Choose leaf-mold-resistant tomato cultivars.",
        ],
        "important_notes": [
            "Spores survive well on greenhouse structures; clean thoroughly between growing seasons.",
        ],
    },
    "Septoria Leaf Spot": {
        "summary": "A common fungal leaf disease (Septoria lycopersici) causing numerous small circular spots with dark borders and gray centers.",
        "symptoms": [
            "Small circular spots with dark brown edges and tan/gray centers",
            "Tiny black fungal fruiting bodies visible inside spot centers",
            "Starts on lowest leaves and progresses upward",
        ],
        "treatment": [
            "Strip off infected lower leaves and dispose of them in sealed trash.",
            "Apply copper, chlorothalonil, or potassium bicarbonate sprays every 7-10 days as needed.",
        ],
        "protection": [
            "Stake and prune tomatoes to keep foliage off the soil.",
            "Apply straw or plastic mulch to prevent soil splash.",
            "Control solanaceous weeds around the growing bed.",
        ],
        "important_notes": [
            "Usually does not infect fruit directly, but heavy leaf loss lowers overall crop yield.",
        ],
    },
    "Two-Spotted Spider Mites": {
        "summary": "Tiny sap-sucking arachnid pests (Tetranychus urticae) that thrive in hot, dry, dusty conditions.",
        "symptoms": [
            "Fine yellow or white stippling (speckling) on upper leaf surfaces",
            "Silky fine webbing on undersides of leaves and growing tips",
            "Bronzing, drying, and curling of heavily infested leaves",
        ],
        "treatment": [
            "Spray strong water jets on leaf undersides to knock mites off.",
            "Apply insecticidal soap, neem oil, or horticultural oil thoroughly underneath leaves.",
            "Introduce predatory mites (Phytoseiulus persimilis) for biological control.",
        ],
        "protection": [
            "Avoid water stress and dusty conditions around plants.",
            "Avoid broad-spectrum insecticides that kill natural mite predators.",
        ],
        "important_notes": [
            "Check leaf undersides with a magnifying lens—spider mites reproduce rapidly in hot weather.",
        ],
    },
    "Target Spot": {
        "summary": "A fungal disease (Corynespora cassiicola) producing necrotic lesions with faint concentric rings on leaves and fruit.",
        "symptoms": [
            "Small pinpoint brown specks expanding into target-like necrotic rings",
            "Yellowing around lesions leading to leaf drop",
            "Dark sunken spots may appear on ripening fruit",
        ],
        "treatment": [
            "Remove lower infected leaves and improve canopy airflow.",
            "Apply labeled protectant fungicides at first symptoms.",
        ],
        "protection": [
            "Avoid excess nitrogen fertilization and prolonged leaf wetness.",
            "Rotate crops and clear plant debris after harvest.",
        ],
        "important_notes": [
            "Often looks similar to Early Blight; careful symptom checks help confirm diagnosis.",
        ],
    },
    "Tomato Yellow Leaf Curl Virus": {
        "summary": "A destructive viral disease transmitted primarily by silverleaf whiteflies (Bemisia tabaci).",
        "symptoms": [
            "Upward curling and cupping of young leaves",
            "Yellowing (chlorosis) along leaf margins and between veins",
            "Severe stunting of plant growth and blossom drop",
        ],
        "treatment": [
            "There is no chemical cure for viral infections; remove and bag infected plants early to stop spread.",
            "Control whitefly vectors using yellow sticky traps, neem oil, or insecticidal soap.",
        ],
        "protection": [
            "Use fine insect-proof netting for seedlings and greenhouses.",
            "Plant TYLCV-resistant tomato varieties.",
            "Keep weeds cleared around the growing area.",
        ],
        "important_notes": [
            "Early removal of infected plants protects the rest of your crop from whitefly transmission.",
        ],
    },
    "Tomato Mosaic Virus": {
        "summary": "A highly contagious tobamovirus spread mechanically by hands, tools, clothing, and infected seed.",
        "symptoms": [
            "Light and dark green mottled or mosaic patterns on leaves",
            "Distorted, narrow, or fern-like leaf shapes",
            "Reduced fruit size and uneven ripening",
        ],
        "treatment": [
            "Remove infected plants immediately (do not compost).",
            "Wash hands thoroughly with soap and disinfect tools with a 10% bleach or trisodium phosphate solution.",
        ],
        "protection": [
            "Use virus-tested seeds and resistant varieties.",
            "Avoid handling plants after using tobacco products without washing hands.",
        ],
        "important_notes": [
            "The virus remains stable on tools and dried plant debris for long periods.",
        ],
    },
}


def get_plant_guide(plant: str, condition: str, is_healthy: bool, confidence_pct: float) -> dict[str, Any]:
    """Return structured explanation, symptoms, treatment, protection, and notes."""
    if is_healthy:
        return {
            "source": "Built-in Plant Guide",
            "explanation": (
                f"Your {plant} leaf looks healthy (model confidence: {confidence_pct:.1f}%). "
                "The foliage shows uniform green coloration without visible fungal lesions, bacterial spots, or viral mottling."
            ),
            "symptoms": [
                "Even green leaf tone and healthy firmness",
                "No necrotic spots, concentric rings, or yellow halos detected",
            ],
            "solution": [
                "No disease treatment is needed right now.",
                "Continue consistent morning watering at the root zone.",
            ],
            "protection": [
                f"Inspect your {plant} leaves weekly (especially undersides) for early pests or spots.",
                "Maintain good airflow, mulched soil, and balanced nutrients.",
                "Rotate crops each season to prevent soil-borne pathogens.",
            ],
            "important_notes": [
                "Routine weekly checks help catch fungal or pest issues before they spread.",
            ],
        }

    entry = DISEASE_GUIDE.get(
        condition,
        {
            "summary": f"{condition} detected on {plant} leaf (confidence {confidence_pct:.1f}%).",
            "symptoms": ["Abnormal discoloration, spotting, or tissue damage on the leaf surface."],
            "treatment": [
                "Isolate affected foliage and remove severely damaged leaves.",
                "Consult a local agricultural extension officer for targeted treatment.",
            ],
            "protection": [
                "Avoid overhead watering and improve air circulation around plants.",
                "Sanitize pruning tools after touching affected plants.",
            ],
            "important_notes": [
                "Inspect nearby plants within 24-48 hours, especially in warm or humid weather.",
            ],
        },
    )
    return {
        "source": "Built-in Plant Guide",
        "explanation": entry["summary"],
        "symptoms": entry["symptoms"],
        "solution": entry["treatment"],
        "protection": entry["protection"],
        "important_notes": entry["important_notes"],
    }
