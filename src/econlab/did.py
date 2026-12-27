"""2x2 difference-in-differences."""
def did_2x2(treat_pre,treat_post,control_pre,control_post):
    m=lambda v:sum(v)/len(v)
    return {"did":(m(treat_post)-m(treat_pre))-(m(control_post)-m(control_pre)),
            "treat_change":m(treat_post)-m(treat_pre),"control_change":m(control_post)-m(control_pre)}
