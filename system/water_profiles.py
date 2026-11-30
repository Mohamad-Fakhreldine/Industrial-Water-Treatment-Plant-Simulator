from system.water import Water

raw_water = Water(
    temperature=22,
    turbidity=80,
    suspended_solids=100,
    ph=6.8,
    tds=800,
    conductivity=1200,
    hardness=250,
    alkalinity=120,
    free_chlorine=0,
    organic_matter=15,
    bacteria_count=100000
)

sediment_free_water = Water(
    temperature=22,
    turbidity=10,
    suspended_solids=10,
    ph=6.8,
    tds=800,
    conductivity=1200,
    hardness=250,
    alkalinity=120,
    free_chlorine=0,
    organic_matter=15,
    bacteria_count=100000
)

carbon_treated_water = Water(
    temperature=22,
    turbidity=5,
    suspended_solids=5,
    ph=6.8,
    tds=790,
    conductivity=1185,
    hardness=250,
    alkalinity=120,
    free_chlorine=0,
    organic_matter=2,
    bacteria_count=100000
)

clean_water = Water(
    temperature=22,
    turbidity=0.1,
    suspended_solids=0,
    ph=7.0,
    tds=20,
    conductivity=30,
    hardness=5,
    alkalinity=10,
    free_chlorine=0,
    organic_matter=0.1,
    bacteria_count=0
)