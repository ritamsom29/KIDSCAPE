"""
Consistent, poseable SVG Character Rigs for all 5 KIDSCAPE comics.
Every character preserves exact proportions, clothing, colors, and facial features
across all pages, while supporting multiple expressions and poses.
"""

INK = "#18243E"


def _eyes_and_brows(expr: str, cx: float, cy: float, eye_dx: float = 11) -> str:
    if expr == "laughing":
        return f"""
        <path d="M {cx-eye_dx-6} {cy} Q {cx-eye_dx} {cy-7} {cx-eye_dx+6} {cy}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
        <path d="M {cx+eye_dx-6} {cy} Q {cx+eye_dx} {cy-7} {cx+eye_dx+6} {cy}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
        """
    if expr == "wink":
        return f"""
        <circle cx="{cx-eye_dx}" cy="{cy}" r="4.5" fill="{INK}"/>
        <circle cx="{cx-eye_dx-1.5}" cy="{cy-1.5}" r="1.5" fill="#FFFFFF"/>
        <path d="M {cx+eye_dx-6} {cy} Q {cx+eye_dx} {cy-6} {cx+eye_dx+6} {cy}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
        """
    brow_y = cy - 11
    brow_tilt = ""
    if expr == "worried":
        brow_tilt = f"""
        <path d="M {cx-eye_dx-6} {brow_y+3} L {cx-eye_dx+5} {brow_y-1}" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>
        <path d="M {cx+eye_dx-5} {brow_y-1} L {cx+eye_dx+6} {brow_y+3}" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>
        """
    elif expr == "surprised":
        brow_tilt = f"""
        <path d="M {cx-eye_dx-5} {brow_y-4} Q {cx-eye_dx} {brow_y-8} {cx-eye_dx+5} {brow_y-4}" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>
        <path d="M {cx+eye_dx-5} {brow_y-4} Q {cx+eye_dx} {brow_y-8} {cx+eye_dx+5} {brow_y-4}" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>
        """
    elif expr == "determined":
        brow_tilt = f"""
        <path d="M {cx-eye_dx-6} {brow_y-1} L {cx-eye_dx+6} {brow_y+2}" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/>
        <path d="M {cx+eye_dx-6} {brow_y+2} L {cx+eye_dx+6} {brow_y-1}" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/>
        """
    else:
        brow_tilt = f"""
        <path d="M {cx-eye_dx-5} {brow_y} Q {cx-eye_dx} {brow_y-3} {cx-eye_dx+5} {brow_y}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>
        <path d="M {cx+eye_dx-5} {brow_y} Q {cx+eye_dx} {brow_y-3} {cx+eye_dx+5} {brow_y}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>
        """
    r = 5.2 if expr == "surprised" else 4.4
    return f"""
    {brow_tilt}
    <circle cx="{cx-eye_dx}" cy="{cy}" r="{r}" fill="{INK}"/>
    <circle cx="{cx-eye_dx-1.4}" cy="{cy-1.6}" r="1.6" fill="#FFFFFF"/>
    <circle cx="{cx+eye_dx}" cy="{cy}" r="{r}" fill="{INK}"/>
    <circle cx="{cx+eye_dx-1.4}" cy="{cy-1.6}" r="1.6" fill="#FFFFFF"/>
    """


def _mouth(expr: str, cx: float, cy: float) -> str:
    if expr in ("happy", "laughing", "wink"):
        return f'<path d="M {cx-8} {cy} Q {cx} {cy+9} {cx+8} {cy}" fill="{"#D9604C" if expr=="laughing" else "none"}" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>'
    if expr == "surprised":
        return f'<ellipse cx="{cx}" cy="{cy+2}" rx="4.5" ry="6" fill="#D9604C" stroke="{INK}" stroke-width="2.4"/>'
    if expr == "worried":
        return f'<path d="M {cx-7} {cy+4} Q {cx} {cy-2} {cx+7} {cy+4}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
    if expr == "curious":
        return f'<path d="M {cx-6} {cy+1} Q {cx+1} {cy+4} {cx+7} {cy-1}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
    return f'<path d="M {cx-7} {cy} Q {cx} {cy+6} {cx+7} {cy}" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>'


def draw_leo(expr: str = "happy", pose: str = "standing", prop: str = "") -> str:
    """Leo: 9-year-old boy, messy brown hair, freckles, tan vest, orange-striped shirt, red scarf, blue pants, brown boots."""
    arm_right = (
        f'<path d="M 22 25 L 48 8" stroke="#F49D52" stroke-width="11" stroke-linecap="round"/><path d="M 22 25 L 48 8" stroke="{INK}" stroke-width="3" fill="none"/>'
        if pose in ("pointing", "cheering")
        else f'<path d="M 20 26 Q 34 40 30 58" stroke="#F49D52" stroke-width="10" stroke-linecap="round" fill="none"/><path d="M 20 26 Q 34 40 30 58" stroke="{INK}" stroke-width="2.8" fill="none"/>'
    )
    prop_svg = ""
    if prop == "map":
        prop_svg = f'<g transform="translate(18,32) rotate(-8)"><rect x="0" y="0" width="38" height="26" rx="4" fill="#FDE68A" stroke="{INK}" stroke-width="2.5"/><path d="M 6 18 Q 16 6 30 14" stroke="#C85A32" stroke-width="2" stroke-dasharray="3 2" fill="none"/><circle cx="30" cy="14" r="3" fill="#E04F33"/></g>'
    elif prop == "compass":
        prop_svg = f'<g transform="translate(28,36)"><circle cx="0" cy="0" r="10" fill="#F6C95E" stroke="{INK}" stroke-width="2.5"/><circle cx="0" cy="0" r="6.5" fill="#FFFDF7"/><polygon points="0,-5 2,0 0,5 -2,0" fill="#D94E34"/></g>'
    elif prop == "key":
        prop_svg = f'<g transform="translate(34,26) rotate(-25)"><circle cx="0" cy="0" r="7" fill="#7CE8FF" stroke="{INK}" stroke-width="2.2"/><rect x="6" y="-2" width="16" height="4" fill="#7CE8FF" stroke="{INK}" stroke-width="2"/></g>'

    leg_shift = 8 if pose == "walking" else 0
    return f"""
    <g>
      <ellipse cx="0" cy="126" rx="30" ry="7" fill="rgba(24,36,62,0.14)"/>
      <!-- Legs & Boots -->
      <path d="M -12 72 L {-15-leg_shift} 112" stroke="#456B94" stroke-width="14" stroke-linecap="round"/>
      <path d="M 12 72 L {15+leg_shift} 112" stroke="#456B94" stroke-width="14" stroke-linecap="round"/>
      <ellipse cx="{-17-leg_shift}" cy="118" rx="11" ry="7" fill="#8C583A" stroke="{INK}" stroke-width="2.8"/>
      <ellipse cx="{17+leg_shift}" cy="118" rx="11" ry="7" fill="#8C583A" stroke="{INK}" stroke-width="2.8"/>
      <!-- Striped Shirt & Tan Vest -->
      <path d="M -21 20 L 21 20 L 24 74 L -24 74 Z" fill="#F7A048" stroke="{INK}" stroke-width="3"/>
      <line x1="-21" y1="36" x2="21" y2="36" stroke="#D96B27" stroke-width="4"/>
      <line x1="-22" y1="52" x2="22" y2="52" stroke="#D96B27" stroke-width="4"/>
      <path d="M -22 20 L -7 20 L -7 74 L -24 74 Z" fill="#D9BF93" stroke="{INK}" stroke-width="2.8"/>
      <path d="M 7 20 L 22 20 L 24 74 L 7 74 Z" fill="#D9BF93" stroke="{INK}" stroke-width="2.8"/>
      <!-- Left Arm -->
      <path d="M -20 26 Q -34 42 -28 58" stroke="#F49D52" stroke-width="10" stroke-linecap="round" fill="none"/>
      <circle cx="-28" cy="60" r="6" fill="#F8C8A0" stroke="{INK}" stroke-width="2.5"/>
      {arm_right}
      <circle cx="{48 if pose in ('pointing','cheering') else 30}" cy="{8 if pose in ('pointing','cheering') else 60}" r="6" fill="#F8C8A0" stroke="{INK}" stroke-width="2.5"/>
      <!-- Red Knitted Scarf -->
      <path d="M -18 22 Q 0 32 18 22 Q 20 12 0 14 Q -20 12 -18 22 Z" fill="#D94E34" stroke="{INK}" stroke-width="2.8"/>
      <path d="M 8 22 L 18 46 L 6 48 L 1 25 Z" fill="#C23E26" stroke="{INK}" stroke-width="2.5"/>
      <!-- Head -->
      <circle cx="0" cy="-12" r="27" fill="#FAD2B0" stroke="{INK}" stroke-width="3"/>
      <!-- Blush & Freckles -->
      <ellipse cx="-14" cy="-5" rx="5" ry="3" fill="#F4978E" opacity="0.55"/>
      <ellipse cx="14" cy="-5" rx="5" ry="3" fill="#F4978E" opacity="0.55"/>
      <circle cx="-11" cy="-7" r="1.1" fill="#A85A3A"/><circle cx="-15" cy="-4" r="1.1" fill="#A85A3A"/>
      <circle cx="11" cy="-7" r="1.1" fill="#A85A3A"/><circle cx="15" cy="-4" r="1.1" fill="#A85A3A"/>
      {_eyes_and_brows(expr, 0, -14, 10)}
      <path d="M -1 -8 L 2 -4 L -1 -3" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>
      {_mouth(expr, 0, 2)}
      <!-- Messy Brown Hair -->
      <path d="M -28 -14 Q -32 -36 -10 -44 Q 0 -48 14 -42 Q 32 -36 28 -12 Q 22 -26 8 -26 Q -4 -34 -16 -24 Q -23 -24 -28 -14 Z" fill="#6E4427" stroke="{INK}" stroke-width="3"/>
      <path d="M -14 -40 L -8 -50 L 0 -42 L 10 -50 L 14 -39" fill="#6E4427" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>
      {prop_svg}
    </g>
    """


def draw_milo(expr: str = "happy", pose: str = "standing", prop: str = "") -> str:
    """Milo: Friendly russet-orange fox with white-tipped fluffy tail and sage-green satchel."""
    return f"""
    <g>
      <ellipse cx="0" cy="96" rx="28" ry="6" fill="rgba(24,36,62,0.14)"/>
      <!-- Fluffy Tail -->
      <path d="M 14 70 Q 52 54 46 28 Q 34 24 22 44 Q 14 58 10 68 Z" fill="#E36D2D" stroke="{INK}" stroke-width="3"/>
      <path d="M 46 28 Q 49 38 38 45 Q 32 34 40 27 Z" fill="#FFFDF7" stroke="{INK}" stroke-width="2.4"/>
      <!-- Body -->
      <ellipse cx="0" cy="60" rx="20" ry="28" fill="#E36D2D" stroke="{INK}" stroke-width="3"/>
      <ellipse cx="0" cy="62" rx="11" ry="20" fill="#FFF7EA"/>
      <!-- Paws -->
      <ellipse cx="-10" cy="89" rx="7" ry="5" fill="#2A262B" stroke="{INK}" stroke-width="2.4"/>
      <ellipse cx="10" cy="89" rx="7" ry="5" fill="#2A262B" stroke="{INK}" stroke-width="2.4"/>
      <path d="M -16 48 Q -28 56 -22 68" stroke="#E36D2D" stroke-width="8" stroke-linecap="round" fill="none"/>
      <path d="M 16 48 Q 30 38 28 28" stroke="#E36D2D" stroke-width="8" stroke-linecap="round" fill="none"/>
      <!-- Sage-Green Satchel -->
      <line x1="-14" y1="38" x2="18" y2="66" stroke="#5A7D5A" stroke-width="4.5"/>
      <rect x="6" y="56" width="22" height="18" rx="4" fill="#7EA172" stroke="{INK}" stroke-width="2.6"/>
      <path d="M 6 62 L 28 62" stroke="{INK}" stroke-width="2"/>
      <!-- Head & Ears -->
      <polygon points="-24,-10 -18,-38 -4,-18" fill="#E36D2D" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>
      <polygon points="-20,-14 -17,-30 -8,-18" fill="#FAD2B0"/>
      <polygon points="24,-10 18,-38 4,-18" fill="#E36D2D" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>
      <polygon points="20,-14 17,-30 8,-18" fill="#FAD2B0"/>
      <ellipse cx="0" cy="6" rx="24" ry="20" fill="#E36D2D" stroke="{INK}" stroke-width="3"/>
      <path d="M -22 10 Q -8 24 0 24 Q 8 24 22 10 Q 10 8 0 14 Q -10 8 -22 10 Z" fill="#FFF7EA"/>
      {_eyes_and_brows(expr, 0, 2, 10)}
      <circle cx="0" cy="11" r="4" fill="{INK}"/>
      {_mouth(expr, 0, 15)}
    </g>
    """


def draw_luna(expr: str = "happy", pose: str = "flying", prop: str = "") -> str:
    """Luna: Magical iridescent blue-violet songbird with golden starlight crest."""
    wing_up = "M -12 -2 Q -36 -26 -24 -2 Q -18 8 -8 4 Z" if pose == "flying" else "M -10 2 Q -22 14 -14 22 Q -6 14 -6 4 Z"
    return f"""
    <g>
      <!-- Shimmer Aura -->
      <circle cx="0" cy="0" r="30" fill="#B59DFF" opacity="0.24"/>
      <!-- Tail feathers -->
      <path d="M 10 12 L 34 26 L 26 8 Z" fill="#6C5CE7" stroke="{INK}" stroke-width="2.4"/>
      <path d="M 12 8 L 38 14 L 24 2 Z" fill="#5BA8E6" stroke="{INK}" stroke-width="2.4"/>
      <!-- Body -->
      <ellipse cx="0" cy="4" rx="16" ry="14" fill="#6EB6F7" stroke="{INK}" stroke-width="2.8"/>
      <ellipse cx="-3" cy="8" rx="9" ry="8" fill="#ECE6F9"/>
      <!-- Wing -->
      <path d="{wing_up}" fill="#7B68AE" stroke="{INK}" stroke-width="2.6"/>
      <!-- Golden Crest -->
      <path d="M -4 -10 L -8 -22 L 0 -14 L 5 -22 L 4 -10 Z" fill="#FDE68A" stroke="{INK}" stroke-width="2.2"/>
      <!-- Eye & Beak -->
      <circle cx="-6" cy="-2" r="3.4" fill="{INK}"/><circle cx="-7" cy="-3" r="1.2" fill="#FFFFFF"/>
      <polygon points="-15,-1 -24,3 -15,6" fill="#F29F3D" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>
      <!-- Sparkles -->
      <circle cx="24" cy="-16" r="2.5" fill="#FDE68A"/>
      <circle cx="-28" cy="18" r="2" fill="#FDE68A"/>
    </g>
    """


def draw_badger_barnaby(expr: str = "curious", pose: str = "standing", prop: str = "") -> str:
    """Barnaby the Badger: Round brass spectacles, patterned sage-tan vest, satchel."""
    return f"""
    <g>
      <ellipse cx="0" cy="108" rx="30" ry="7" fill="rgba(24,36,62,0.14)"/>
      <path d="M -14 78 L -16 102 M 14 78 L 16 102" stroke="#4F555E" stroke-width="12" stroke-linecap="round"/>
      <ellipse cx="0" cy="52" rx="26" ry="34" fill="#ECE7DC" stroke="{INK}" stroke-width="3"/>
      <path d="M -22 28 L 22 28 L 24 76 L -24 76 Z" fill="#9E8B63" stroke="{INK}" stroke-width="2.8"/>
      <line x1="0" y1="28" x2="0" y2="76" stroke="{INK}" stroke-width="2.2"/>
      <!-- Badger Head -->
      <ellipse cx="0" cy="-6" rx="26" ry="23" fill="#F7F4ED" stroke="{INK}" stroke-width="3"/>
      <path d="M -19 -22 Q -10 -12 -10 8 L -20 8 Q -24 -8 -19 -22 Z" fill="#3B414C"/>
      <path d="M 19 -22 Q 10 -12 10 8 L 20 8 Q 24 -8 19 -22 Z" fill="#3B414C"/>
      <circle cx="-18" cy="-24" r="7" fill="#3B414C" stroke="{INK}" stroke-width="2.5"/>
      <circle cx="18" cy="-24" r="7" fill="#3B414C" stroke="{INK}" stroke-width="2.5"/>
      <!-- Brass Spectacles -->
      <circle cx="-10" cy="-6" r="8" fill="rgba(225,241,253,0.45)" stroke="#C9963B" stroke-width="2.6"/>
      <circle cx="10" cy="-6" r="8" fill="rgba(225,241,253,0.45)" stroke="#C9963B" stroke-width="2.6"/>
      <line x1="-2" y1="-6" x2="2" y2="-6" stroke="#C9963B" stroke-width="2.4"/>
      <circle cx="-10" cy="-6" r="3" fill="{INK}"/><circle cx="10" cy="-6" r="3" fill="{INK}"/>
      <ellipse cx="0" cy="5" rx="4.5" ry="3.5" fill="{INK}"/>
      {_mouth(expr, 0, 10)}
    </g>
    """


def draw_owl_ollie(expr: str = "happy", pose: str = "standing", prop: str = "") -> str:
    """Ollie the Owl: Golden-brown owl with spreadable wings and warm chest feathers."""
    wings = (
        f'<path d="M -18 22 Q -52 -6 -42 36 Q -28 42 -16 32 Z" fill="#C48947" stroke="{INK}" stroke-width="2.8"/><path d="M 18 22 Q 52 -6 42 36 Q 28 42 16 32 Z" fill="#C48947" stroke="{INK}" stroke-width="2.8"/>'
        if pose == "flying"
        else f'<path d="M -20 18 Q -30 42 -18 58 L -14 36 Z" fill="#B57A39" stroke="{INK}" stroke-width="2.8"/><path d="M 20 18 Q 30 42 18 58 L 14 36 Z" fill="#B57A39" stroke="{INK}" stroke-width="2.8"/>'
    )
    return f"""
    <g>
      {wings}
      <ellipse cx="0" cy="34" rx="22" ry="30" fill="#D59A54" stroke="{INK}" stroke-width="3"/>
      <ellipse cx="0" cy="38" rx="14" ry="20" fill="#F9E5BF"/>
      <circle cx="0" cy="0" r="22" fill="#D59A54" stroke="{INK}" stroke-width="3"/>
      <circle cx="-9" cy="-2" r="9" fill="#FFFDF5" stroke="{INK}" stroke-width="2.2"/>
      <circle cx="9" cy="-2" r="9" fill="#FFFDF5" stroke="{INK}" stroke-width="2.2"/>
      <circle cx="-9" cy="-2" r="4" fill="{INK}"/><circle cx="-10" cy="-3" r="1.4" fill="#FFF"/>
      <circle cx="9" cy="-2" r="4" fill="{INK}"/><circle cx="8" cy="-3" r="1.4" fill="#FFF"/>
      <polygon points="-4,4 4,4 0,12" fill="#E88B2B" stroke="{INK}" stroke-width="2.2"/>
    </g>
    """


def draw_squirrel_pip(expr: str = "happy", pose: str = "standing", prop: str = "") -> str:
    """Pip the Squirrel: Nimble red squirrel with big curly tail and acorn compass."""
    return f"""
    <g>
      <ellipse cx="0" cy="74" rx="20" ry="5" fill="rgba(24,36,62,0.14)"/>
      <path d="M 10 58 Q 48 48 42 10 Q 34 -12 18 6 Q 12 20 20 34 Q 10 46 8 56 Z" fill="#D95E2B" stroke="{INK}" stroke-width="3"/>
      <ellipse cx="0" cy="46" rx="15" ry="22" fill="#E66E38" stroke="{INK}" stroke-width="3"/>
      <ellipse cx="-2" cy="48" rx="8" ry="15" fill="#FDE6C4"/>
      <circle cx="0" cy="14" r="17" fill="#E66E38" stroke="{INK}" stroke-width="3"/>
      <polygon points="-12,2 -14,-14 -4,0" fill="#E66E38" stroke="{INK}" stroke-width="2.6"/>
      <polygon points="12,2 14,-14 4,0" fill="#E66E38" stroke="{INK}" stroke-width="2.6"/>
      {_eyes_and_brows(expr, 0, 12, 7)}
      <circle cx="0" cy="18" r="3" fill="{INK}"/>
      {_mouth(expr, 0, 21)}
    </g>
    """


def draw_fawn_clover(expr: str = "happy", pose: str = "standing", prop: str = "") -> str:
    """Clover the Fawn: Gentle spotted deer with warm cream muzzle and expressive ears."""
    return f"""
    <g>
      <ellipse cx="0" cy="108" rx="26" ry="6" fill="rgba(24,36,62,0.14)"/>
      <path d="M -12 72 L -14 104 M 12 72 L 14 104" stroke="#B67644" stroke-width="8" stroke-linecap="round"/>
      <ellipse cx="0" cy="54" rx="20" ry="26" fill="#C98850" stroke="{INK}" stroke-width="3"/>
      <circle cx="-7" cy="48" r="3" fill="#FFF6E5"/><circle cx="7" cy="56" r="3" fill="#FFF6E5"/><circle cx="4" cy="42" r="2.5" fill="#FFF6E5"/>
      <rect x="-8" y="14" width="16" height="24" fill="#C98850" stroke="{INK}" stroke-width="2.8"/>
      <ellipse cx="-20" cy="-6" rx="10" ry="6" transform="rotate(-25 -20 -6)" fill="#C98850" stroke="{INK}" stroke-width="2.6"/>
      <ellipse cx="20" cy="-6" rx="10" ry="6" transform="rotate(25 20 -6)" fill="#C98850" stroke="{INK}" stroke-width="2.6"/>
      <ellipse cx="0" cy="0" rx="19" ry="18" fill="#C98850" stroke="{INK}" stroke-width="3"/>
      <ellipse cx="0" cy="8" rx="11" ry="8" fill="#FCECD4"/>
      {_eyes_and_brows(expr, 0, -2, 8)}
      <ellipse cx="0" cy="6" rx="4" ry="3" fill="{INK}"/>
      {_mouth(expr, 0, 10)}
    </g>
    """


def draw_mia(expr: str = "curious", pose: str = "standing", prop: str = "lantern") -> str:
    """Mia: 8-year-old girl, dark braided pigtails, soft lavender hoodie with gold stars, yellow boots, brass lantern."""
    lantern = (
        f'<g transform="translate(32,36)"><line x1="0" y1="0" x2="0" y2="10" stroke="{INK}" stroke-width="2.4"/><rect x="-9" y="10" width="18" height="22" rx="4" fill="#FFE680" stroke="{INK}" stroke-width="2.5"/><circle cx="0" cy="21" r="14" fill="#FDE68A" opacity="0.45"/><circle cx="0" cy="21" r="5" fill="#FFFDF5"/></g>'
        if prop == "lantern"
        else ""
    )
    return f"""
    <g>
      <ellipse cx="0" cy="124" rx="28" ry="7" fill="rgba(24,36,62,0.15)"/>
      <!-- Braids -->
      <path d="M -24 -10 Q -36 12 -30 34" stroke="#2D232E" stroke-width="9" stroke-linecap="round" fill="none"/>
      <path d="M 24 -10 Q 36 12 30 34" stroke="#2D232E" stroke-width="9" stroke-linecap="round" fill="none"/>
      <!-- Legs & Yellow Boots -->
      <path d="M -11 72 L -13 102" stroke="#364C70" stroke-width="13" stroke-linecap="round"/>
      <path d="M 11 72 L 13 102" stroke="#364C70" stroke-width="13" stroke-linecap="round"/>
      <rect x="-22" y="96" width="18" height="24" rx="6" fill="#F5C836" stroke="{INK}" stroke-width="2.8"/>
      <rect x="4" y="96" width="18" height="24" rx="6" fill="#F5C836" stroke="{INK}" stroke-width="2.8"/>
      <!-- Lavender Star Hoodie -->
      <path d="M -23 20 L 23 20 L 27 74 L -27 74 Z" fill="#C4B0EE" stroke="{INK}" stroke-width="3"/>
      <rect x="-13" y="48" width="26" height="16" rx="6" fill="#B19CE4" stroke="{INK}" stroke-width="2.2"/>
      <circle cx="-10" cy="34" r="2.5" fill="#FDE68A"/><circle cx="11" cy="38" r="2.5" fill="#FDE68A"/><circle cx="0" cy="28" r="2" fill="#FDE68A"/>
      <!-- Arms -->
      <path d="M -22 25 Q -32 42 -26 56" stroke="#C4B0EE" stroke-width="10" stroke-linecap="round" fill="none"/>
      <path d="M 22 25 L 33 38" stroke="#C4B0EE" stroke-width="10" stroke-linecap="round" fill="none"/>
      <!-- Head -->
      <circle cx="0" cy="-12" r="26" fill="#F1C29B" stroke="{INK}" stroke-width="3"/>
      <path d="M -27 -14 Q -24 -42 0 -42 Q 24 -42 27 -14 Q 14 -28 0 -22 Q -14 -28 -27 -14 Z" fill="#2D232E" stroke="{INK}" stroke-width="2.8"/>
      <ellipse cx="-13" cy="-4" rx="5" ry="3" fill="#F4978E" opacity="0.5"/>
      <ellipse cx="13" cy="-4" rx="5" ry="3" fill="#F4978E" opacity="0.5"/>
      {_eyes_and_brows(expr, 0, -13, 10)}
      {_mouth(expr, 0, 2)}
      {lantern}
    </g>
    """


def draw_pippin_star(expr: str = "happy") -> str:
    """Pippin the shy little star from The Mystery of the Lost Star."""
    return f"""
    <g>
      <circle cx="0" cy="0" r="34" fill="#FDE68A" opacity="0.38"/>
      <polygon points="0,-26 8,-9 27,-7 13,6 17,25 0,15 -17,25 -13,6 -27,-7 -8,-9" fill="#FFE066" stroke="{INK}" stroke-width="2.8" stroke-linejoin="round"/>
      {_eyes_and_brows(expr, 0, -2, 6)}
      {_mouth(expr, 0, 7)}
    </g>
    """


def draw_bolt(expr: str = "curious", pose: str = "standing", prop: str = "") -> str:
    """Bolt: Rounded sky-blue robot with glowing amber circular eyes, coiled antenna, and chest panel."""
    mouth_svg = (
        f'<path d="M -9 10 Q 0 18 9 10" fill="none" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/>'
        if expr in ("happy", "laughing")
        else f'<line x1="-8" y1="12" x2="8" y2="12" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/>'
    )
    chest_glow = "#FDE68A" if expr in ("happy", "laughing") else "#D7F3FF"
    prop_svg = ""
    if prop == "brush":
        prop_svg = f'<g transform="translate(34,34) rotate(-20)"><rect x="-2" y="0" width="4" height="24" fill="#B67644" stroke="{INK}" stroke-width="1.8"/><polygon points="-4,0 4,0 0,-9" fill="#F27D42" stroke="{INK}" stroke-width="1.8"/></g>'
    elif prop == "cookie":
        prop_svg = f'<circle cx="34" cy="48" r="10" fill="#E6A962" stroke="{INK}" stroke-width="2.4"/>'

    return f"""
    <g>
      <ellipse cx="0" cy="112" rx="28" ry="7" fill="rgba(24,36,62,0.14)"/>
      <!-- Legs -->
      <rect x="-17" y="76" width="12" height="28" rx="5" fill="#7AC0EE" stroke="{INK}" stroke-width="2.8"/>
      <rect x="5" y="76" width="12" height="28" rx="5" fill="#7AC0EE" stroke="{INK}" stroke-width="2.8"/>
      <ellipse cx="-11" cy="106" rx="10" ry="6" fill="#5BA8E6" stroke="{INK}" stroke-width="2.6"/>
      <ellipse cx="11" cy="106" rx="10" ry="6" fill="#5BA8E6" stroke="{INK}" stroke-width="2.6"/>
      <!-- Torso -->
      <rect x="-24" y="24" width="48" height="54" rx="16" fill="#8CD0F9" stroke="{INK}" stroke-width="3"/>
      <rect x="-14" y="36" width="28" height="20" rx="5" fill="{chest_glow}" stroke="{INK}" stroke-width="2.4"/>
      <line x1="-8" y1="43" x2="8" y2="43" stroke="{INK}" stroke-width="2"/>
      <!-- Arms -->
      <path d="M -24 34 Q -36 48 -30 62" stroke="#7AC0EE" stroke-width="10" stroke-linecap="round" fill="none"/>
      <path d="M 24 34 Q 38 42 34 52" stroke="#7AC0EE" stroke-width="10" stroke-linecap="round" fill="none"/>
      <!-- Antenna -->
      <path d="M 0 -34 Q -6 -42 2 -47 Q 8 -52 0 -58" fill="none" stroke="{INK}" stroke-width="2.8"/>
      <circle cx="0" cy="-60" r="4.5" fill="#F27D42" stroke="{INK}" stroke-width="2.2"/>
      <!-- Head -->
      <ellipse cx="0" cy="-6" rx="30" ry="26" fill="#9ED9FB" stroke="{INK}" stroke-width="3"/>
      <circle cx="-12" cy="-8" r="8.5" fill="#2A344B" stroke="{INK}" stroke-width="2.4"/>
      <circle cx="12" cy="-8" r="8.5" fill="#2A344B" stroke="{INK}" stroke-width="2.4"/>
      <circle cx="-12" cy="-8" r="4.5" fill="#FDB833"/>
      <circle cx="12" cy="-8" r="4.5" fill="#FDB833"/>
      {mouth_svg}
      {prop_svg}
    </g>
    """


def draw_maya(expr: str = "happy", pose: str = "standing", prop: str = "sunflower") -> str:
    """Maya: Cheerful 8-year-old in yellow overalls, striped shirt, holding sunflower or paintbrush."""
    sunflower = (
        f'<g transform="translate(34,26)"><line x1="0" y1="0" x2="0" y2="32" stroke="#4CA87A" stroke-width="4"/><circle cx="0" cy="0" r="12" fill="#FBC02D" stroke="{INK}" stroke-width="2.2"/><circle cx="0" cy="0" r="6" fill="#6E4427"/></g>'
        if prop == "sunflower"
        else ""
    )
    return f"""
    <g>
      <ellipse cx="0" cy="122" rx="28" ry="6" fill="rgba(24,36,62,0.14)"/>
      <path d="M -11 74 L -13 110 M 11 74 L 13 110" stroke="#F6C945" stroke-width="13" stroke-linecap="round"/>
      <ellipse cx="-14" cy="116" rx="10" ry="6" fill="#C26D44" stroke="{INK}" stroke-width="2.5"/>
      <ellipse cx="14" cy="116" rx="10" ry="6" fill="#C26D44" stroke="{INK}" stroke-width="2.5"/>
      <path d="M -20 22 L 20 22 L 23 76 L -23 76 Z" fill="#FAD3B0" stroke="{INK}" stroke-width="2.8"/>
      <path d="M -18 22 L 18 22 L 22 76 L -22 76 Z" fill="#F8C83E" stroke="{INK}" stroke-width="3"/>
      <path d="M -20 26 Q -32 42 -26 58" stroke="#F6A25E" stroke-width="9" stroke-linecap="round" fill="none"/>
      <path d="M 20 26 L 34 40" stroke="#F6A25E" stroke-width="9" stroke-linecap="round" fill="none"/>
      <circle cx="0" cy="-10" r="25" fill="#FAD2B0" stroke="{INK}" stroke-width="3"/>
      <path d="M -27 -12 Q -28 -38 0 -40 Q 28 -38 27 -12 Q 16 -24 0 -22 Q -16 -24 -27 -12 Z" fill="#6E4427" stroke="{INK}" stroke-width="2.8"/>
      <ellipse cx="-12" cy="-2" rx="4.5" ry="2.8" fill="#F4978E" opacity="0.55"/>
      <ellipse cx="12" cy="-2" rx="4.5" ry="2.8" fill="#F4978E" opacity="0.55"/>
      {_eyes_and_brows(expr, 0, -11, 9)}
      {_mouth(expr, 0, 3)}
      {sunflower}
    </g>
    """


def draw_tenali(expr: str = "happy", pose: str = "standing", prop: str = "scroll") -> str:
    """Tenali: Witty court scholar in crisp white dhoti, bright orange-yellow silk angavastram, traditional tilak."""
    prop_svg = ""
    if prop == "scroll":
        prop_svg = f'<g transform="translate(30,22) rotate(-18)"><rect x="0" y="0" width="12" height="32" rx="4" fill="#FDE68A" stroke="{INK}" stroke-width="2.4"/></g>'
    elif prop == "mango":
        prop_svg = f'<ellipse cx="32" cy="40" rx="8" ry="11" fill="#F7B32B" stroke="{INK}" stroke-width="2.2"/>'

    return f"""
    <g>
      <ellipse cx="0" cy="128" rx="30" ry="7" fill="rgba(24,36,62,0.14)"/>
      <!-- White Dhoti & Kurta -->
      <path d="M -22 66 L 22 66 L 26 116 L 4 116 L 0 88 L -4 116 L -26 116 Z" fill="#FFFDF8" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>
      <path d="M -20 20 L 20 20 L 22 70 L -22 70 Z" fill="#FFFFFF" stroke="{INK}" stroke-width="3"/>
      <!-- Orange-Gold Silk Angavastram -->
      <path d="M -21 20 Q 0 38 21 20 L 25 68 L 12 72 L -16 32 Z" fill="#F28C28" stroke="{INK}" stroke-width="2.8"/>
      <path d="M -18 20 L -22 64 L -10 64 L -8 24 Z" fill="#F7B32B" stroke="{INK}" stroke-width="2.4"/>
      <!-- Arms -->
      <path d="M -20 26 Q -34 44 -26 56" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round" fill="none"/>
      <path d="M 20 26 L 34 38" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round" fill="none"/>
      <!-- Head & Tilak -->
      <circle cx="0" cy="-12" r="26" fill="#E3A577" stroke="{INK}" stroke-width="3"/>
      <path d="M -3 -30 L -3 -19 M 3 -30 L 3 -19 M -4 -19 L 4 -19" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round"/>
      <line x1="0" y1="-29" x2="0" y2="-20" stroke="#D93B2B" stroke-width="2.4" stroke-linecap="round"/>
      {_eyes_and_brows(expr, 0, -12, 10)}
      {_mouth(expr, 0, 3)}
      {prop_svg}
    </g>
    """


def draw_king(expr: str = "surprised", pose: str = "standing") -> str:
    """King Krishnadevaraya: Royal Vijayanagara crown, purple/gold robe."""
    return f"""
    <g>
      <ellipse cx="0" cy="130" rx="32" ry="7" fill="rgba(24,36,62,0.14)"/>
      <path d="M -26 22 L 26 22 L 32 122 L -32 122 Z" fill="#7B3E8C" stroke="{INK}" stroke-width="3"/>
      <path d="M -10 22 L 10 22 L 12 122 L -12 122 Z" fill="#F2B138" stroke="{INK}" stroke-width="2.4"/>
      <circle cx="0" cy="-12" r="25" fill="#DDA074" stroke="{INK}" stroke-width="3"/>
      <!-- Ornate Gold Crown -->
      <polygon points="-22,-26 -18,-52 -6,-36 0,-56 6,-36 18,-52 22,-26" fill="#F7C242" stroke="{INK}" stroke-width="2.8" stroke-linejoin="round"/>
      {_eyes_and_brows(expr, 0, -12, 9)}
      <path d="M -12 -1 Q 0 5 12 -1" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linecap="round"/>
      {_mouth(expr, 0, 6)}
    </g>
    """


CHARACTER_REGISTRY = {
    "leo": draw_leo,
    "milo": draw_milo,
    "luna": draw_luna,
    "barnaby": draw_badger_barnaby,
    "ollie": draw_owl_ollie,
    "pip": draw_squirrel_pip,
    "clover": draw_fawn_clover,
    "mia": draw_mia,
    "pippin": draw_pippin_star,
    "bolt": draw_bolt,
    "maya": draw_maya,
    "tenali": draw_tenali,
    "king": draw_king,
}


def render_character(name: str, x: float, y: float, scale: float = 1.0, flip: bool = False, expr: str = "happy", pose: str = "standing", prop: str = "") -> str:
    fn = CHARACTER_REGISTRY.get(name)
    if not fn:
        return ""
    import inspect
    sig = inspect.signature(fn)
    kwargs = {}
    if "expr" in sig.parameters:
        kwargs["expr"] = expr
    if "pose" in sig.parameters:
        kwargs["pose"] = pose
    if "prop" in sig.parameters:
        kwargs["prop"] = prop
    inner = fn(**kwargs)
    sx = -scale if flip else scale
    return f'<g transform="translate({x},{y}) scale({sx},{scale})">{inner}</g>'
