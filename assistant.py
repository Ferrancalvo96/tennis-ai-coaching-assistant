import os
DRILLS={"technical":"Controlled crosscourt rally with a target zone.","tactical":"Practice recovery position after a directional change.","physical":"Coach-supervised movement quality practice.","mental":"Practice a consistent between-point routine."}

def draft(scores, use_ai=False):
    if set(scores)!=set(DRILLS) or any(not 0<=v<=100 for v in scores.values()):
        raise ValueError("Invalid domain scores")
    priority=min(scores,key=scores.get)
    baseline=f"Review {priority}. Example drill: {DRILLS[priority]} Coach approval required."
    if not use_ai:
        return baseline
    from openai import OpenAI
    client=OpenAI(timeout=20,max_retries=0)
    response=client.chat.completions.create(model=os.getenv("OPENAI_MODEL","gpt-4o-mini"),messages=[
        {"role":"system","content":"Draft a short illustrative tennis practice note for coach review. No medical advice, workload prescription, or claims about real athletes. Use only the supplied fictional ratings and drill."},
        {"role":"user","content":str(scores)+" "+baseline}])
    return "AI draft — coach review required: "+(response.choices[0].message.content or baseline)
