"""ExplainFrame Studio — portfolio sample S6 (CONCEPT SAMPLE, made-up brand "Botbuddy Labs", kids robotics).
"How does a robot 'see'? (sensors)". Simple English for kids 8-14 + parents. Style: colourful character (a cute robot 'Bolt').
caption = exactly what the voice says. Markup: *accent*, {green}. "v" = visual note (not spoken)."""
BRAND = {"name": "Botbuddy Labs", "handle": "@botbuddy.labs"}
VOICE = {"id": "N8CqI3qXFmT0tJHnzlrq",  # Arfa - Energetic and Lively (library, Indian English) — tried at voice step
         "lang": "en", "tags": ["[curious]", "[excited]", "[clearly]", "[playful]", "[clearly]", "[clearly]", "[confident]", "[excited]", "[cheerful]"]}
LINES = [
    {"caption": "Robots don't have eyes like us. So how does a robot see?",
     "v": "robot Bolt blinks with blank screen-eyes, '?' above"},
    {"caption": "With *sensors*! Let's meet three of them.",
     "v": "three sensor cards fan out: ultrasonic, infrared, camera"},
    {"caption": "The *ultrasonic* sensor sends out a sound too high for us to hear, and listens for the echo.",
     "v": "sound rings travel from Bolt to a wall and bounce back"},
    {"caption": "A quick echo means the wall is close — just like a bat!",
     "v": "echo timer short -> 'CLOSE!'; a bat doodle does the same"},
    {"caption": "The *infrared* sensor shines invisible light at the floor. White bounces it back, black soaks it up.",
     "v": "under-view: IR beams on a white floor bounce, on the black line vanish"},
    {"caption": "That's how a robot follows a black line!",
     "v": "top view: Bolt follows a curvy black track"},
    {"caption": "The *camera* sees tiny dots called pixels, and AI finds shapes — like a ball or a face.",
     "v": "zoom into pixel grid; outlines snap around a ball and a smiley face"},
    {"caption": "Then the robot's brain decides: wall ahead? Turn left!",
     "v": "Bolt's chest shows IF wall < 20 cm -> TURN LEFT, Bolt turns"},
    {"caption": "Build your own robot with {Botbuddy Labs} — follow for more!",
     "v": "CTA: Botbuddy wordmark, Bolt waves, FOLLOW"},
]
