"""How what happened changes what two people are to each other.

A table says which outcomes do this: by the title of a story and the way that it went. The journal
keeps its own copy of the web between people and changes that, so the world itself stays as it was
made, and taking an outcome back takes the change back too.
"""
FRIENDS,RIVAL,PARTED,TRUSTS,SUSPECTS="friends","rival","parted","trusts","suspects"
OVER=""  # what there was is over, and nothing has taken its place

CHANGES={
# Long stories.
"A Seat Kept Warm":dict(LIT=FRIENDS,GUEST=FRIENDS),
"The Letter Carrier’s Last Round":dict(READ=FRIENDS),
"The Price of the Kiln":dict(SHARE=PARTED),
"Two Keys to the Yard":dict(HALVES=PARTED,WAGES=PARTED,BENCH=PARTED),
# Events.
"Bad Water":dict(either=RIVAL,other=SUSPECTS),
"The Empty Bed":dict(either=FRIENDS,other=FRIENDS),
# What grew out of a rivalry.
"Keeping Score":dict(one=FRIENDS),
"The Same Side of the Table":dict(one=FRIENDS),
"A Better Bow":dict(one=FRIENDS),
"The Better Attendance":dict(two=FRIENDS),
"A Race to Be Last":dict(two=FRIENDS),
"The Last Word":dict(one=FRIENDS,two=PARTED),
# Out of a debt.
"Paid in Kind":dict(one=FRIENDS,two=FRIENDS),
"Interest":dict(one=TRUSTS),
"Quits":dict(one=FRIENDS,two=FRIENDS),
"Time to Collect":dict(two=FRIENDS),
"A Debt in Company":dict(two=FRIENDS),
"The Interest in Evening Hours":dict(one=FRIENDS,two=FRIENDS),
"The Same Favor Again":dict(one=PARTED,two=FRIENDS),
# Out of trust.
"One Honest Opinion":dict(one=FRIENDS),
"What Was Told at Night":dict(one=FRIENDS,two=SUSPECTS),
# Out of suspicion.
"A Pattern of Behavior":dict(one=FRIENDS,two=OVER),
"Cleared":dict(one=TRUSTS,two=TRUSTS),
"A Careful Greeting":dict(one=TRUSTS,two=TRUSTS),
"The Unbroken Seal":dict(two=OVER),
"The Sideways Look":dict(one=TRUSTS,two=TRUSTS),
"Said Aloud":dict(one=FRIENDS,two=PARTED),
# Out of lessons.
"The Lesson Nobody Planned":dict(one=FRIENDS),
"The Examination":dict(one=FRIENDS,two=FRIENDS),
# Out of a break.
"Two Ways Round the Square":dict(one=FRIENDS),
"The Thing Left Behind":dict(one=FRIENDS),
"Asked About by Name":dict(two=FRIENDS),
}
SINCE="since “"
# What can end in a break. Cozy worlds leave these out.
HARSH={"The Last Word","The Same Favor Again","What Was Told at Night","Said Aloud"}


def apply(edges,title,choice,people):
    """The ties after an outcome. Family stays family, whatever happens."""
    kind=CHANGES.get(title,{}).get(choice)
    if kind is None or len(people)<2 or people[0]==people[1]:
        return edges
    a,b=people[:2]
    kept=[e for e in edges if e[1]=="kin" or {e[0],e[2]}!={a,b}]
    return [*kept,(a,kind,b,SINCE+title+"”")] if kind else kept


def news(edge):
    return edge[3].startswith(SINCE)
