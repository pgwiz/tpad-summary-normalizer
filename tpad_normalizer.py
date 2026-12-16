def likert(total_out_of_25):
    if not 0<=total_out_of_25<=25: raise ValueError("total must be 0-25")
    return round(total_out_of_25/5,2)
def school_summary(teachers):
    if not teachers: return {"count":0}
    return {"count":len(teachers),"male":sum(1 for t in teachers if t.get("gender")=="M"),"female":sum(1 for t in teachers if t.get("gender")=="F"),"average_total":round(sum(t["total"] for t in teachers)/len(teachers),2),"average_likert":round(sum(likert(t["observation_total"]) for t in teachers)/len(teachers),2),"actual_lessons_taught":sum(t.get("lessons_taught",0) for t in teachers)}
