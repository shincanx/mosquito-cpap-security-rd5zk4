"""Security Waved Me In -- notes from the night shift inside a mask.

Most mosquito stories start at a window left open a crack.
This one starts at a checkpoint with straps and a hose.
The sleeper has done everything the clinic suggested.
Mask fitted, cushion clean, water chamber filled to the line.
The machine settles into its soft mechanical breathing.
Air comes in measured waves, filtered and slightly warm.
From the outside, the whole arrangement looks secure.
From a mosquito's height, it looks like a building entrance.
There is a lobby, a guard desk, and a very important nose.
The nose cannot roll over or hide beneath a pillow.
It stays exactly where the airflow keeps announcing it.
Every exhale is a small sign saying someone lives here.
Every inhale pulls the welcome mat a little closer.
So the insect does not need stealth or a master plan.
It only needs the confidence of a guest with a reservation.
That is why the line gives security a speaking role.
No human guard is standing beside the bed at 3:11 a.m.
The guard is the seal everyone trusted to stay shut.
The guard is the routine performed half asleep each night.
The guard is the assumption that treated air means safety.
Waving a visitor straight in is a wonderfully lazy failure.
Nobody searched a bag, because the visitor had no bag.
Nobody checked a list, because the list was only breathing.
The mosquito simply arrived looking like it belonged.
Inside the mask, the geography is absurdly convenient.
The bite site is centered, warm, and unable to retreat.
A forearm could be scratched without waking the house.
A nose inside silicone demands a full emergency response.
First the itch, then a hand fumbles with the headgear.
Then the seal sighs, the hose twists, and the room wakes.
The machine keeps blowing as if nothing has happened.
That indifference is part of the comedy too.
Technology maintained the pressure; biology stole the moment.
The time matters because 3:11 is nobody's chosen hour.
It is too late for errands and too early for breakfast.
Even the hallway night-light looks embarrassed to be awake.
A bite then feels less like nature and more like scheduling.
The mosquito sounds pleased with its own punctuality.
It reports the break-in the way a courier reports a delivery.
No apology, no escape route, no dramatic buzzing solo.
Just the facts: the hour, the mask, the nose, the nod.
That flat delivery lets the reader supply the outrage.
Anyone who has worn a mask knows the trapped feeling.
Anyone who has not can still imagine straps on their face.
Both groups understand wanting to scratch and being unable.
The joke also turns protection into an accomplice.
The device meant to help breathing delivered the intruder.
Filtered air became a red carpet with a gentle tailwind.
The front desk never asked why the guest had six legs.
By the time the sleeper sits up, the culprit is gossip.
It will tell the ceiling corner how easy the door was.
It will describe the nose as prime, centrally located lodging.
And security, that imaginary guard, will deny everything.
There is no incident report for a dot on a nose.
There is only a person awake at 3:11, holding a mask.
That final picture is why the confession lands.
The smallest creature in the room defeated the whole system.
It did not defeat it by force, speed, or clever disguise.
It was waved in, which is somehow much worse.
Tomorrow night the straps will be checked twice as carefully.
The cushion will be pressed down like a seal on an envelope.
None of that will erase the legend of the lobby guest.
Somewhere above the wardrobe, it is still telling the story.
The nose was lovely, it says, and security was charming.
"""

import os

# One line, three facts the bounty asks for -- the hour it happened,
# the place in the room, and the exact spot that got bitten --
# plus the guard whose lazy nod made the whole visit possible.
ENTRY = "3:11 a.m. inside your CPAP mask, I bit your nose — security waved me straight in."


def main():
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
