from app.services.ai_parser import parse_with_ai


message = (
    "Mujhe parso Gurgaon se Jaipur sleeper me "
    "2 logo ki confirmed ticket chahiye"
)

result = parse_with_ai(message)

print(result.model_dump_json(indent=2))