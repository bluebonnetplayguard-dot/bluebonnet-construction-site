"""Site content for bluebonnetconstructiongroup.com.

Everything a visitor reads lives here, so copy changes don't need template edits.
Rules from the owner: claim only what is confirmed (insured crews, Google Verified
business, 21-month 0% financing, 24/7 response, residential and commercial work,
based in Tomball). No years in business, licenses, awards, testimonials or
"free estimate" wording until he confirms them.
"""

# The business phone lives ONLY here. Pages, buttons, schema, forms, the share image and
# /assets/js/business-contact.js all read it from this one setting.
BUSINESS_CONTACT = {
    "phone": "+13469131275",
    "displayPhone": "(346) 913-1275",
    "callLink": "tel:+13469131275",
    "textLink": "sms:+13469131275",
}
PHONE = BUSINESS_CONTACT["displayPhone"]
# Prefilled text for "Text us" buttons (works on iPhone and Android).
SMS_GREETING = "Hi Bluebonnet Construction Group, I'd like an estimate for: "

SITE = {
    "name": "Bluebonnet Construction Group",
    "legal": "Bluebonnet Construction Group Holdings",
    "url": "https://bluebonnetconstructiongroup.com",
    "phone": BUSINESS_CONTACT["displayPhone"],
    "tel": BUSINESS_CONTACT["phone"],
    "call": BUSINESS_CONTACT["callLink"],
    "text": BUSINESS_CONTACT["textLink"],
    "email": "brennan@bluebonnetconstructiongroup.com",
    "street": "410 Chestnut Business Park Drive",
    "city": "Tomball", "region": "TX", "zip": "77375",
    "lat": 30.0972, "lon": -95.6161,
    "owner": "Brennan Brooks",
    "tagline": "Safety. Quality. Trust.",
    # Lead form: paste a Zapier Catch Hook URL here to post leads straight to Zapier.
    # Empty = the form opens the visitor's email app addressed to SITE["email"].
    "form_endpoint": "",
    "year": 2026,
}

# Confirmed by the owner. Used in trust rows and the spec table.
TRUST = [
    ("Insured crews", "Certificates of insurance for your vendor file on request."),
    ("Google Verified business", "Listed and verified with Google."),
    ("24/7 response", "Storm damage, vehicle impacts and urgent site problems, any hour."),
    ("21-month 0% financing*", "For qualified customers, through a third-party lender."),
]

# ---------------------------------------------------------------- services
# art = illustration key in art.py.  Add a dict here to add a service page.
SERVICES = [
  {
    "slug": "drainage-civil", "name": "Drainage & Civil", "short": "Drainage",
    "art": "drainage", "group": "Both",
    "title": "French Drains & Drainage Contractor in Tomball, TX | Bluebonnet Construction Group",
    "desc": "French drains, catch basins, swales, culverts and standing-water correction for homes, lots and commercial sites in Tomball and NW Houston. Insured crews. Call " + PHONE + ".",
    "h1": "French drains and drainage that move water off your property",
    "lead": "We find where the water comes from and where it needs to go, then build the drainage to get it there, for homes, lots and commercial sites.",
    "card": "French drains, catch basins, swales and culverts that move water away.",
    "included": [
        ("French drains", "Perforated pipe in a gravel trench that collects water below the surface and carries it off."),
        ("Catch basins and trench drains", "Surface inlets at the low spots, tied into solid pipe runs."),
        ("Swales and grading", "Shaped, gently sloped channels that steer surface water where it can leave the property."),
        ("Downspout tie-ins", "Gutter water piped underground instead of dumped against the slab."),
        ("Culverts and ditching", "Driveway crossings and roadside ditches that keep water moving."),
        ("Standing-water correction", "Low yards and water against foundations, diagnosed and fixed."),
    ],
    "signs": ["Water stands in the yard a day after rain", "Mud or water collects against the foundation", "Downspouts dump onto the lawn or slab", "A driveway culvert backs up or washes out"],
    "who": "Homeowners, landowners, builders and commercial properties.",
    "faq": [
        ("How do you figure out what drainage I need?", "We walk the property, look at where water comes from, where it sits and where it can legally leave, and check the grade. The written proposal spells out the fix and why."),
        ("French drain, swale or catch basin: which one?", "It depends on the water. Surface water from a storm usually needs grading, a swale or inlets. Water that soaks in and sits below the surface is where a French drain helps. Many yards need a combination, and we explain the reasoning in the proposal."),
        ("Do I need a permit?", "Sometimes. Rules differ between the City of Tomball, unincorporated Harris County and Montgomery County, and floodplain lots have extra rules. We check what applies to your address before work starts."),
        ("Can I send photos first?", "Yes. Text photos and a short description to " + PHONE + " and we'll tell you what we need to see on site."),
    ],
    "cost": ["Length of pipe and depth of trench", "How far the water has to travel to a legal outfall", "Number of inlets, basins and downspout connections", "Access for equipment and restoration of grass, beds or concrete"],
  },
  {
    "slug": "site-work-excavation", "name": "Site Work & Excavation", "short": "Site work",
    "art": "sitework", "group": "Both",
    "title": "Land Clearing, House Pads & Excavation in Tomball, TX | Bluebonnet Construction Group",
    "desc": "Land clearing, excavation, house and building pads, grading, trenching and gravel driveways in Tomball, Magnolia and NW Houston. Insured crews. Call " + PHONE + ".",
    "h1": "Land clearing, pads and dirt work that set up everything after",
    "lead": "Clearing, excavation, pads and grading done right the first time, so the foundation, driveway or building that comes next starts on solid, level ground.",
    "card": "Clearing, excavation, house and building pads, grading and trenching.",
    "included": [
        ("Land clearing", "Brush and tree removal to open up a lot, a pad site or a fence line."),
        ("House pads and building pads", "Fill placed and compacted in lifts to the elevation your builder needs."),
        ("Rough and final grading", "Grades set with a laser level so water drains away from what you build."),
        ("Excavation and trenching", "Digging for utilities, footings and drainage runs."),
        ("Gravel driveways and access roads", "Base and rock for driveways, equipment yards and construction access."),
        ("Hauling and spreading", "Fill, topsoil and spoils moved where they need to go."),
    ],
    "signs": ["You're building a house, shop or barn on raw land", "The lot is overgrown or wooded", "Your builder needs a pad at a set elevation", "You need a driveway or access road for equipment"],
    "who": "Landowners, homebuilders, general contractors and commercial sites.",
    "faq": [
        ("Do you call 811 before digging?", "Texas law requires notice to the one-call center at least 48 hours before excavation, not counting weekends and holidays. Utility locates are requested before we dig."),
        ("How do you build a pad that lasts?", "Fill goes down in layers and each layer is compacted before the next, up to the elevation on your plans. Clay-rich ground around Tomball moves with moisture, so preparation matters as much as the dirt."),
        ("Can you clear just part of a lot?", "Yes. We mark what stays and what goes with you before any equipment moves."),
        ("Do I need a permit to fill or grade?", "It depends on where the property is. Unincorporated Harris County requires a permit for development and has fill rules; Montgomery County and the City of Tomball have their own. We check before work starts."),
    ],
    "cost": ["Acreage and how dense the brush and trees are", "Cubic yards of fill and how far it hauls", "Pad size and height above existing ground", "Access, soil conditions and how the site drains"],
  },
  {
    "slug": "concrete", "name": "Concrete", "short": "Concrete",
    "art": "concrete", "group": "Both",
    "title": "Concrete Driveways, Slabs & Flatwork in Tomball, TX | Bluebonnet Construction Group",
    "desc": "Concrete driveways, shop and building slabs, sidewalks, patios, equipment pads and repairs in Tomball and Greater Houston. Insured crews. Call " + PHONE + ".",
    "h1": "Concrete driveways, slabs and flatwork built for Texas ground",
    "lead": "Flatwork and slabs formed, reinforced and finished for Texas soil and Texas weather, from a single sidewalk to a shop slab.",
    "card": "Driveways, shop slabs, sidewalks, pads and repairs.",
    "included": [
        ("Shop and building slabs", "Slabs formed and reinforced to your plans."),
        ("Driveways and approaches", "New driveways, replacements and the apron to the street."),
        ("Sidewalks, patios and ramps", "Walks, patios and accessible ramps."),
        ("Equipment and dumpster pads", "Pads sized for the load that sits on them."),
        ("Curb and gutter repair", "Damaged sections cut out and replaced."),
        ("Removal and replacement", "Broken or heaved concrete torn out and poured back."),
    ],
    "signs": ["A driveway or walk is cracked, sunken or heaved", "You need a slab for a shop, barn or addition", "Equipment or dumpsters are tearing up the ground", "A curb or ramp is damaged"],
    "who": "Homeowners, shops and commercial properties.",
    "faq": [
        ("What goes under a good slab?", "Prepared and compacted subgrade, a base layer, a vapor barrier where it's called for, and reinforcement set up off the ground so it ends up inside the concrete, not under it."),
        ("Can you match an existing driveway?", "We can tie new sections into existing concrete. Color and texture never match exactly on day one, and we'll tell you what to expect."),
        ("How long before I can drive on it?", "It depends on the mix and the weather. We'll give you the timing for your pour in writing."),
        ("Do you remove the old concrete?", "Yes. Tear-out and haul-off are listed on the proposal when they're part of the job."),
    ],
    "cost": ["Square footage and thickness", "Reinforcement and finish", "Tear-out and haul-off of old concrete", "Site prep, access and pump needs"],
  },
  {
    "slug": "bollard-installation", "name": "Bollard Installation", "short": "Bollards",
    "art": "bollard", "group": "Commercial",
    "title": "Commercial Bollard Installation in Greater Houston | Bluebonnet Construction Group",
    "desc": "Fixed, removable and decorative-sleeve steel bollards set in concrete to protect storefronts, people and equipment across Greater Houston. Call " + PHONE + ".",
    "h1": "Steel bollards that stop vehicles before they reach the door",
    "lead": "Fixed, removable and decorative-sleeve bollards installed to the manufacturer's specifications to protect storefronts, entries, utilities and pedestrians.",
    "card": "Steel safety bollards set in concrete at storefronts and equipment.",
    "included": [
        ("Layout and utility locates", "Positions marked and utilities located before any digging."),
        ("Core drilling or footing excavation", "Through existing concrete or into open ground."),
        ("Concrete-filled steel pipe bollards", "Set in concrete footings for impact resistance."),
        ("Removable and collapsible bollards", "For access lanes that open when needed."),
        ("Decorative sleeves and safety yellow", "Finished to match the property."),
        ("Replacement of damaged bollards", "Hit bollards cut out and reset."),
    ],
    "signs": ["Parking faces directly into a storefront or entry", "Gas meters, transformers or equipment sit near traffic", "A bollard has been hit and leans", "Pedestrians cross a drive lane"],
    "who": "Retail centers, gas stations, warehouses, schools and municipal sites.",
    "faq": [
        ("Can you install bollards in an existing parking lot?", "Yes. We core or saw-cut the existing concrete, set the footing and patch around it."),
        ("Fixed or removable?", "Fixed bollards protect permanently. Removable ones keep a lane open for deliveries or emergency access. We'll lay out options at the site walk."),
        ("Do you replace bollards after a vehicle hit?", "Yes. With 24/7 response we can make the area safe quickly and schedule the replacement."),
        ("Can work happen after hours?", "Ask us. Scheduling around business hours is part of the proposal."),
    ],
    "cost": ["Number of bollards and spacing", "Core drilling versus open excavation", "Bollard type: fixed, removable or sleeved", "Patch and restoration around each one"],
  },
  {
    "slug": "commercial-property-maintenance", "name": "Commercial Property Maintenance", "short": "Property maintenance",
    "art": "maintenance", "group": "Commercial",
    "title": "Commercial Property Maintenance in NW Houston | Bluebonnet Construction Group",
    "desc": "Scheduled and on-call concrete, drainage, bollard, fence and make-ready repairs for retail centers, offices, churches and HOAs across Greater Houston. Call " + PHONE + ".",
    "h1": "One contractor for the repairs that keep a property open",
    "lead": "Scheduled and on-call upkeep for retail centers, offices, churches and HOAs, with one accountable contact for concrete, drainage and site repairs.",
    "card": "Scheduled and on-call upkeep for retail, offices, churches and HOAs.",
    "included": [
        ("Concrete and curb repair", "Trip hazards ground down, broken sections replaced."),
        ("Drainage maintenance", "Inlets, pipes and ponding areas cleared and corrected."),
        ("Parking-area repairs", "Bollards, wheel stops and damaged curbs."),
        ("Fence, gate and amenity repairs", "Site features fixed before they become claims."),
        ("Make-ready and punch lists", "Between-tenant work so the next lease starts on time."),
        ("Storm and impact response", "On-call help after storms or vehicle impacts."),
    ],
    "signs": ["Trip hazards or broken curbs on a walking route", "Water ponds in the lot after rain", "A tenant space needs make-ready work", "You're juggling several vendors for small repairs"],
    "who": "Property managers, facility directors, churches, schools and HOAs.",
    "faq": [
        ("Can you work on a recurring schedule?", "Yes. Tell us what you need checked and how often, and we'll propose a schedule."),
        ("Do you provide certificates of insurance?", "Yes. Certificates for your vendor file are available on request."),
        ("What happens when something breaks after hours?", "Call " + PHONE + ". We respond 24/7 to make the site safe."),
        ("Can one proposal cover several small repairs?", "Yes. Itemized proposals list each repair so you can approve all or part."),
    ],
    "cost": ["Number of repair items and their size", "Recurring schedule versus one-time work", "After-hours or weekend scheduling", "Materials and traffic control needs"],
  },
  {
    "slug": "remodels-rollouts", "name": "Remodels & Rollouts", "short": "Remodels",
    "art": "rollout", "group": "Commercial",
    "title": "Commercial Remodels & Multi-Site Rollouts | Bluebonnet Construction Group",
    "desc": "Tenant refreshes, light commercial remodels and repeatable rollout programs across multiple locations, managed by the owner. Greater Houston. Call " + PHONE + ".",
    "h1": "Remodels and rollouts run the same way at every location",
    "lead": "Tenant refreshes, light remodels and repeatable rollout programs across multiple locations, managed by the owner from walk-through to punch list.",
    "card": "Interior refreshes and multi-site rollout programs.",
    "included": [
        ("Site surveys and scope walks", "Every location measured and documented before pricing."),
        ("Demolition and build-back", "Interior demo and rebuild to the new layout."),
        ("Fixture, signage and equipment installs", "Installed to the program's standard."),
        ("Accessibility upgrades", "Ramps, routes and fixtures brought up to the plan."),
        ("Night and weekend work", "Scheduled to keep stores open."),
        ("Photo close-out per site", "Each location documented at turnover."),
    ],
    "signs": ["A brand standard is changing across several stores", "A tenant space needs a refresh between leases", "You need installs done after hours", "You want one contact for multiple locations"],
    "who": "Retail, restaurant, franchise and office operators.",
    "faq": [
        ("How do you keep rollouts consistent?", "One scope, one checklist and photo close-out at every site, run by the same owner."),
        ("Can you work while the store is open?", "Yes, with night and weekend scheduling where the program needs it."),
        ("Do you handle accessibility items?", "We build the accessibility items shown on your plans."),
        ("What areas do you cover?", "Greater Houston, Southeast Texas and Southwest Louisiana. Ask about locations outside that area."),
    ],
    "cost": ["Number of locations and how alike they are", "Demolition and build-back scope", "After-hours scheduling", "Fixtures and equipment supplied by you or by us"],
  },
  {
    "slug": "home-renovations", "name": "Home Renovations", "short": "Home renovations",
    "art": "renovation", "group": "Residential",
    "title": "Home Renovations in Tomball & NW Houston | Bluebonnet Construction Group",
    "desc": "Room-by-room home renovations and repairs: drywall, texture, doors, trim and paint, run by the owner. Tomball and Greater Houston. Call " + PHONE + ".",
    "h1": "Home renovations run by the owner, room by room",
    "lead": "Drywall, texture, doors, trim and paint, with the owner as your one point of contact from the first walk-through to the final punch list.",
    "card": "Room renovations and repairs: drywall, doors, trim and paint.",
    "included": [
        ("Drywall hang, tape and finish", "New walls and ceilings hung, taped, coated and sanded smooth."),
        ("Texture matching", "Repairs blended into the texture already on your walls and ceilings."),
        ("Ceiling and wall repairs", "Access openings, water-stained ceilings and damaged sections cut out and rebuilt."),
        ("Doors and trim", "Doors rehung and adjusted, baseboard and casing replaced, filled and caulked."),
        ("Prime and paint", "Repairs primed, then finish coats on walls, ceilings, doors and trim."),
        ("Clean, protected work area", "Floors and fixtures covered, and the work area cleaned up before we leave."),
    ],
    "signs": ["Walls and ceilings carry years of patches, dings and old repairs", "A room needs new drywall after a plumbing or roof leak is fixed", "Doors stick, trim is missing or the baseboard is damaged", "You're getting a house ready to sell, rent or move into"],
    "who": "Homeowners, landlords, investors and families getting a house ready.",
    "faq": [
        ("Do you work room by room or on the whole house?", "Either. The written proposal lists each room and each repair, so you can approve all of it or only part."),
        ("Can you fix a ceiling after a leak?", "Yes, once the leak itself is fixed. We check that the area is dry, cut out the damaged board, patch it, block the stain and paint."),
        ("Is my house old enough to need lead-safe work?", "If it was built before 1978, federal rules may apply when painted surfaces are sanded, cut or scraped. Tell us the year the house was built and we'll explain how that affects the job before we price it."),
        ("Can I send photos first?", "Yes. Text photos of the rooms to " + PHONE + " and we'll tell you what we need to see on site."),
    ],
    "cost": ["Number of rooms and square feet of drywall", "How much repair is needed before paint", "Doors, trim and materials supplied by you or by us", "Ceiling height, stairwells and furniture to move"],
  },
  {
    "slug": "painting", "name": "Painting", "short": "Painting",
    "art": "painting", "group": "Both",
    "title": "Interior Painting & Drywall Repair in Tomball, TX | Bluebonnet Construction Group",
    "desc": "Interior painting with drywall repair, texture matching, priming, doors and trim for homes and businesses in Tomball and Greater Houston. Call " + PHONE + ".",
    "h1": "Painting done right, from the first patch to the final coat",
    "lead": "Walls, ceilings, doors and trim painted after the repairs are done properly, so the finish looks right when the light hits it.",
    "card": "Interior painting with drywall repair, doors and trim.",
    "included": [
        ("Patch and sand", "Nail holes, anchors, dings and cracks filled and sanded flat."),
        ("Texture matched", "Repaired spots blended into the existing wall and ceiling texture."),
        ("Prime the repairs", "Patches and stains primed so they don't show through the paint."),
        ("Two finish coats", "Walls and ceilings rolled corner to corner, not just touched up."),
        ("Doors and trim", "Doors, frames and baseboard filled, caulked and painted."),
        ("Floors and fixtures protected", "Floors, furniture and fixtures covered, edges taped, and the room left clean."),
    ],
    "signs": ["Walls show patches, scuffs or old touch-ups in a different sheen", "Doors and trim are chipped or yellowed", "A ceiling has a water stain from an old leak", "You're getting ready to sell, rent or move in"],
    "who": "Homeowners, landlords, offices and small businesses.",
    "faq": [
        ("Do you repair the walls before painting?", "Yes. Patching, sanding, texture and primer come first. That prep is what makes the paint look right."),
        ("Can you match my existing color?", "Bring us the paint can or a chip, or we'll test a small patch and check it in the room before we paint the whole wall."),
        ("Is my house old enough to need lead-safe work?", "If it was built before 1978, federal rules may apply when painted surfaces are sanded, cut or scraped. Tell us the year the house was built and we'll explain how that affects the job before we price it."),
        ("Can I send photos first?", "Yes. Text photos of the rooms to " + PHONE + " and we'll tell you what we need to see on site."),
    ],
    "cost": ["Square feet of walls and ceilings", "How much patching and texture is needed", "Number of doors and linear feet of trim", "Ceiling height, stairwells and furniture to move"],
  },
  {
    "slug": "holiday-lighting", "name": "Holiday Lighting", "short": "Holiday lighting",
    "art": "lighting", "group": "Both",
    "title": "Holiday Light Installation in Tomball & NW Houston | Bluebonnet Construction Group",
    "desc": "Professional Christmas light installation, service and take-down for homes, storefronts, churches and HOAs in Tomball and Greater Houston. Call " + PHONE + ".",
    "h1": "Holiday lighting hung safely, serviced and taken down",
    "lead": "Clean, professional holiday lighting for storefronts, offices, churches and homes, installed safely by insured crews and taken down after the season.",
    "card": "Christmas light installation, service and take-down.",
    "included": [
        ("Design walk-through", "We look at the rooflines, trees and entries with you and quote it."),
        ("Rooflines, trees and entries", "Straight runs and clean corners."),
        ("Commercial-grade lights and clips", "Lights that hold up for the season."),
        ("Ladder and lift work", "Done by insured crews."),
        ("Service calls during the season", "Outages fixed."),
        ("Take-down", "Removed after the holidays."),
    ],
    "signs": ["You don't want to be on a ladder", "A storefront or church needs a clean, even display", "Last year's lights failed halfway through", "You want it taken down for you in January"],
    "who": "Businesses, churches, HOAs and homeowners.",
    "faq": [
        ("When should I book?", "As early as you can. Install dates fill up as the season gets closer."),
        ("Do you take the lights down?", "Yes. Take-down after the holidays is part of the service."),
        ("What if a section goes out?", "Call us and we'll schedule a service call during the season."),
        ("Do you work on commercial buildings?", "Yes, including storefronts, offices and churches, with lift work where needed."),
    ],
    "cost": ["Linear feet of roofline and number of trees", "Height and lift needs", "Lights supplied or reused", "Timers, power and take-down"],
  },
]

PROCESS = [
    ("Walk the property", "Brennan walks the site with you, looks at where water sits, what's underground and how equipment gets in."),
    ("Price it in writing", "You get an itemized proposal with clear terms: 50% to schedule, 50% when the work is complete."),
    ("Clear and prepare", "Brush and obstacles come out, layout is marked and utility locates are requested before any digging."),
    ("Dig and lay what goes underground", "Trenches, pipe, basins and culverts go in at the right slope, bedded in gravel."),
    ("Build the pad, slab or structure", "Fill is compacted in layers, forms and reinforcement are set, and concrete is placed."),
    ("Finish grade and clean up", "Final grades send water away, disturbed ground is restored and the site is left clean."),
    ("Walk it together", "We walk the finished work with you. The final 50% is due when the work is complete."),
]

FAQ = [
    ("Do you work on homes or only commercial properties?", "Both. We work for homeowners and landowners as well as property managers, businesses, churches, schools and HOAs."),
    ("What areas do you serve?", "We're based in Tomball and work across Greater Houston, Southeast Texas and Southwest Louisiana, including Magnolia, Cypress, Spring, The Woodlands, Conroe, Hockley, Katy, Houston, Waller, Beaumont and Lake Charles."),
    ("How does payment work?", "Every job gets a written, itemized proposal. Typically 50% is due to schedule the work and 50% when it's complete."),
    ("Do you offer financing?", "Yes. 21-month 0% financing is available to qualified customers through a third-party lender, subject to credit approval."),
    ("Are your crews insured?", "Yes. Certificates of insurance are available on request for your vendor file."),
    ("Can I send photos before a site visit?", "Yes. Text photos and a short description to " + PHONE + ". It helps us come prepared."),
    ("How fast can you respond to an emergency?", "We offer 24/7 response for urgent problems like storm damage, vehicle impacts or water where it shouldn't be."),
]

# Distances are computed from the Tomball office at build time.
AREAS = [
    ("tomball", "Tomball", "TX", 30.0972, -95.6161, "Harris"),
    ("magnolia", "Magnolia", "TX", 30.2094, -95.7508, "Montgomery"),
    ("cypress", "Cypress", "TX", 29.9691, -95.6972, "Harris"),
    ("spring", "Spring", "TX", 30.0799, -95.4172, "Harris"),
    ("the-woodlands", "The Woodlands", "TX", 30.1658, -95.4613, "Montgomery"),
    ("conroe", "Conroe", "TX", 30.3119, -95.4561, "Montgomery"),
    ("hockley", "Hockley", "TX", 30.0244, -95.8436, "Harris"),
    ("katy", "Katy", "TX", 29.7858, -95.8245, "Harris / Fort Bend / Waller"),
    ("houston", "Houston", "TX", 29.7604, -95.3698, "Harris"),
    ("waller", "Waller", "TX", 30.0566, -95.9269, "Waller"),
    ("beaumont", "Beaumont", "TX", 30.0802, -94.1266, "Jefferson"),
    ("lake-charles", "Lake Charles", "LA", 30.2266, -93.2174, "Calcasieu Parish"),
]

# Completed jobs for /projects/. Leave "show": False until the owner confirms the
# job and adds photos (put files in assets/media/projects/).
PROJECTS = [
    {"show": False, "title": "Drainage correction", "place": "Tomball, TX", "cat": "Drainage", "photo": "", "summary": ""},
    {"show": False, "title": "Land clearing and shop pad", "place": "Magnolia, TX", "cat": "Site work", "photo": "", "summary": ""},
    {"show": False, "title": "Site grading and excavation", "place": "Southeast Texas", "cat": "Site work", "photo": "", "summary": ""},
    {"show": False, "title": "Concrete foundation", "place": "Conroe, TX", "cat": "Concrete", "photo": "", "summary": ""},
]
