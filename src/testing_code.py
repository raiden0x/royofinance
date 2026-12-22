from pydantic import SecretStr, BaseModel

class okay(BaseModel):
    ok : SecretStr 
    notok : SecretStr

objective_kill = okay(ok="okay", notok="okay")

if objective_kill.ok == objective_kill.notok:
    print("I will get okay one day")

