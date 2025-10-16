def make_explanation(pred: dict, feats: dict, page: dict):
    ev = []
    if feats.get("nlp_hit_count", 0) > 0:
        ev.append({"type":"text","reason":"Suspicious phrasing","detail":feats.get("nlp_hits","")})
    if feats.get("tld_risky", 0):
        ev.append({"type":"meta","reason":"Risky TLD"})
    if feats.get("ui_sim_top", 0) > 0.75:
        ev.append({"type":"vision","reason":"High UI similarity to known brand","detail":feats.get("ui_sim_brand","")})
    llm = pred.get("llm")
    if llm:
        ev.append({"type":"llm","reason":f"LLM vote: {llm.get('risk_vote')}","detail":"; ".join(llm.get("reasons",[]))})
    return ev[:3]
