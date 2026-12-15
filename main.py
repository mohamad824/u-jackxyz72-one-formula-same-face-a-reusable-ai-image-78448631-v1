import os

TEXT = """NARA-LOCK
FACE(freeze): Nara,34,long-oval,high cheekbones,square chin;wide-set almond brown eyes,amber fleck left iris;straight brows,scar splits right tail;narrow freckled nose;full lower lip,mole left jaw;warm-olive skin;black wavy chin bob,centre part,silver left streak.
STYLE+LIGHT(freeze): 35mm editorial,matte,grain;palette teal/ochre/one brick-red;soft 3200K key left 45° up,teal fill right -2 stops,warm rim hair-right,catchlight 10.
USE: [FACE]+[STYLE+LIGHT] {POSE=3/4,gaze}{WARDROBE=charcoal coat}{CAMERA=85mm f/2.8 waist-up}{SCENE=ochre wall};slots only,swap FACE to reuse.
NEGATIVE: lookalike,younger,filter,plastic skin,extra fingers,mirrored mole/scar,daylight,neon,extra colour.
SCENES,same face/light: 1 rainy tram,red umbrella,streak+mole;2 alpine cabin,cream knit,scarred brow;3 flooded greenhouse,brass key,amber fleck.
CHECK,reject any: spacing/chin/mole-scar sides/streak?key left/catchlight 10/rim right?teal/ochre/one red,olive skin?5 fingers,pores+grain?"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
