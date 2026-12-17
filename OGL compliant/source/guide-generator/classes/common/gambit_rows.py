"""Gambit house-rule rows shared by several tomes. Text is from Gambit-Home-Rules.pdf (R0028 to R0030, #weapon-talents)."""


def weapon_talents(lead=''):
    """The weapon talent row for any class that fights with weapons. lead: one class-specific sentence put first (optional)."""
    return ['Weapon talents (R0028 to R0030, designated rules channel)',
            (lead + ' ' if lead else '') +
            'HOUSE RULE: a weapon talent system. Talents grow with BAB; a basic talent is quick to learn, but higher ones must be taught or '
            'studied from manuals. Only one talent group is active at a time (switch as a free action on your turn), and talents don\'t combine '
            'with caster tools. The basic (BAB 1) talents posted so far: Close (follow through: a free close or unarmed attack at –4 after a '
            'miss), Axes (bleeder: 1d4 bleed), Flails (chain control: a free attack after a disarm or trip), Polearms (backline anchor: attack '
            'through an ally to flank), Spears (spear wall: a readied attack for double damage), Bows (improvised fletcher: special arrows), '
            'Crossbows (tool launcher), Hammers (armor breaker: –2 AC), Heavy blades (stance novice), Light blades (basic fencing), Pistols and '
            'Shotguns. Posted in the designated channel, not on the adopted list: confirm with the GM which talents you can learn.']
