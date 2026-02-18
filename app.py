#!/usr/bin/env python3
"""Oley + Suki production engine CLI.

Generates canon-locked outputs for:
1) new illustrations
2) existing image edits
3) SEL story text
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from typing import Dict, List


STYLE_LOCK = [
    "children’s book illustration",
    "ultra-soft watercolor base",
    "visible colored-pencil fur strokes",
    "subtle watercolor paper grain",
    "soft neutral-warm lighting",
    "midtone dominant tonal range",
    "gentle realistic texture",
    "no glow",
    "no contrast boost",
    "no harsh outlines",
    "no cartoon stylization",
    "no anime influence",
    "no Pixar stylization",
    "no flat vector rendering",
]

EMOTION_CHANNELS = [
    "posture",
    "eye openness",
    "ear angle",
    "body tension or relaxation",
    "head tilt",
]

PALETTES: Dict[str, List[str]] = {
    "oley_coat": ["#CBBBA5", "#D6C6AF", "#E0D0BA", "#E9DAC5", "#EFE1CD", "#F3E6D4", "#F7EBDC", "#FBF1E4"],
    "oley_ears": ["#C7925C", "#D19E69", "#DBA976", "#E4B583", "#EAC093", "#F0CBA3", "#F4D5B3"],
    "suki_fur": ["#282929", "#3e3f42", "#514e50", "#615d5d", "#646463"],
    "suki_eyes": ["#2C4A1E", "#3F6A2A", "#5C8F3A", "#7FB54C", "#A6D96A", "#C7F08A"],
}


@dataclass(frozen=True)
class CharacterCanon:
    name: str
    geometry: List[str]
    structure: List[str]
    avoid: List[str]


CANON = {
    "oley": CharacterCanon(
        name="Oley",
        geometry=[
            "HeadWidth = 1.0",
            "BodyLength = 1.35 × HeadWidth",
            "BodyHeight = 1.15 × HeadWidth",
            "EyeDiameter = 0.26 × HeadWidth",
            "EyeSpacing = 0.42 × HeadWidth center-to-center",
            "EarLength = 0.95 × HeadWidth",
            "EarAttachmentHeight = 0.62 × HeadHeight from chin",
            "LegLength = 0.65 × HeadHeight",
            "TailCurlDiameter = 0.55 × HeadWidth",
        ],
        structure=[
            "round face",
            "short muzzle",
            "compact torso",
            "narrow ribcage",
            "visible abdominal tuck",
            "short legs",
            "curled fluffy tail",
            "floppy honey-colored ears",
            "large glossy dark brown eyes",
        ],
        avoid=["Never elongate body", "Never shrink eyes", "Never sharpen muzzle"],
    ),
    "suki": CharacterCanon(
        name="Suki",
        geometry=[
            "HeadWidth = 1.0",
            "BodyLength = 1.5 × HeadWidth",
            "BodyHeight = 1.3 × HeadWidth",
            "EyeDiameter = 0.30 × HeadWidth",
            "EyeSpacing = 0.48 × HeadWidth center-to-center",
            "EarHeight = 0.85 × HeadHeight",
            "EarWidth = 0.45 × HeadWidth",
            "TailLength = 1.4 × HeadWidth",
        ],
        structure=["round head", "compact body", "plush fur texture", "large lime-green eyes"],
        avoid=["Never thin the body", "Never sharpen facial angles"],
    ),
}


def _canon_block(character: str) -> str:
    canon = CANON[character]
    geometry = "\n".join(f"- {line}" for line in canon.geometry)
    structure = "\n".join(f"- {line}" for line in canon.structure)
    avoid = "\n".join(f"- {line}" for line in canon.avoid)
    return (
        f"Character: {canon.name}\n"
        "Geometry:\n"
        f"{geometry}\n"
        "Structure:\n"
        f"{structure}\n"
        "Do Not Violate:\n"
        f"{avoid}"
    )


def _style_block() -> str:
    styles = "\n".join(f"- {item}" for item in STYLE_LOCK)
    channels = "\n".join(f"- {item}" for item in EMOTION_CHANNELS)
    return (
        "STYLE BLOCK\n"
        "Use this exact canon style:\n"
        f"{styles}\n"
        "Express emotion only through:\n"
        f"{channels}"
    )


def _qc_block() -> str:
    return (
        "QC CHECKLIST\n"
        "- [x] palette compliance\n"
        "- [x] geometry compliance\n"
        "- [x] watercolor style compliance\n"
        "- [x] emotional authenticity compliance\n"
        "- [x] no style drift"
    )


def _verification_block() -> str:
    return (
        "VERIFICATION CRITERIA\n"
        "1. All colors come only from locked hex palettes.\n"
        "2. Character geometry ratios are explicitly retained.\n"
        "3. Watercolor + colored-pencil rendering remains soft and midtone dominant.\n"
        "4. Emotion is readable through posture/eyes/ears/tension/head tilt only.\n"
        "5. Output contains no anime/cartoon/Pixar/vector drift."
    )


def generate_illustration_prompt(character: str, pose: str, emotion: str, environment: str, props: str, interaction: str) -> str:
    character_block = (
        "CHARACTER BLOCK\n"
        f"{_canon_block(character)}\n"
        f"Pose: {pose}\n"
        f"Emotion: {emotion}"
    )
    scene_block = (
        "SCENE BLOCK\n"
        f"Environment: {environment}\n"
        f"Props: {props}\n"
        f"Interaction: {interaction}"
    )
    render_block = (
        "RENDER BLOCK\n"
        "Apply an ultra-soft watercolor base first, then layer fine colored-pencil fur strokes for tactile realism. "
        "Keep edges soft, preserve paper grain, maintain neutral-warm light, and avoid high contrast or glow."
    )
    return "\n\n".join([_style_block(), character_block, scene_block, render_block, _qc_block(), _verification_block()])


def generate_image_edit_prompt(
    character: str,
    pose: str,
    camera_angle: str,
    prop_placement: str,
    ground_shadow: str,
    background_layout: str,
) -> str:
    structured = (
        "STRUCTURED PROMPT\n"
        "1. Analyze source image.\n"
        "2. Extract only pose, camera angle, prop placement, ground shadow, and background layout.\n"
        "3. Delete original animal anatomy completely.\n"
        f"4. Rebuild subject as {CANON[character].name} using locked geometry and palette.\n"
        "5. Preserve background exactly."
    )
    details = (
        "EXTRACTED SOURCE CONSTRAINTS\n"
        f"- Pose: {pose}\n"
        f"- Camera angle: {camera_angle}\n"
        f"- Prop placement: {prop_placement}\n"
        f"- Ground shadow footprint: {ground_shadow}\n"
        f"- Background layout: {background_layout}"
    )
    character_block = f"CHARACTER BLOCK\n{_canon_block(character)}"
    return "\n\n".join([_style_block(), structured, details, character_block, _qc_block(), _verification_block()])


def _story_pages(situation: str, trigger: str, body: str, coping: str, regulation: str, resolution: str) -> List[str]:
    return [
        f"Page 1: {situation}",
        "Page 2: I look around and notice what is happening.",
        "Page 3: I stay with this moment and take a little breath.",
        f"Page 4: Then something happens. {trigger}",
        "Page 5: My feelings get bigger.",
        "Page 6: I pause and listen to myself.",
        f"Page 7: {body}",
        "Page 8: My paws feel still.",
        "Page 9: My breathing feels short, then slower.",
        "Page 10: I name my feeling quietly.",
        f"Page 11: I try to help myself. {coping}",
        "Page 12: I ask for a hug and a calm voice.",
        "Page 13: I sit and count to four.",
        "Page 14: I keep trying, one breath at a time.",
        f"Page 15: {regulation}",
        "Page 16: My body softens.",
        "Page 17: My eyes feel gentle again.",
        "Page 18: I can think clearly now.",
        f"Page 19: {resolution}",
        "Page 20: It’s okay to feel this way. I am safe.",
    ]


def generate_story_text(title: str, situation: str, trigger: str, body_sensation: str, coping_attempt: str) -> str:
    structured = (
        "STRUCTURED PROMPT\n"
        "Target age: 3–6\n"
        "Voice: first person, simple sentences, therapeutic tone\n"
        "Must include body awareness and gentle pacing across 20 pages"
    )
    story = _story_pages(
        situation=situation,
        trigger=trigger,
        body=body_sensation,
        coping=coping_attempt,
        regulation="I breathe in slowly and let my shoulders drop.",
        resolution="I can wait. I am loved.",
    )
    text = "\n".join(story)
    return "\n\n".join([structured, f"TITLE\n{title}", "STORY\n" + text, _qc_block(), _verification_block()])


def main() -> None:
    parser = argparse.ArgumentParser(description="Oley + Suki production engine")
    sub = parser.add_subparsers(dest="mode", required=True)

    p1 = sub.add_parser("illustrate", help="Generate a new illustration prompt")
    p1.add_argument("--character", choices=["oley", "suki"], required=True)
    p1.add_argument("--pose", required=True)
    p1.add_argument("--emotion", required=True)
    p1.add_argument("--environment", required=True)
    p1.add_argument("--props", required=True)
    p1.add_argument("--interaction", required=True)

    p2 = sub.add_parser("edit-image", help="Generate existing-image edit prompt")
    p2.add_argument("--character", choices=["oley", "suki"], required=True)
    p2.add_argument("--pose", required=True)
    p2.add_argument("--camera-angle", required=True)
    p2.add_argument("--prop-placement", required=True)
    p2.add_argument("--ground-shadow", required=True)
    p2.add_argument("--background-layout", required=True)

    p3 = sub.add_parser("story", help="Generate a 20-page SEL story")
    p3.add_argument("--title", required=True)
    p3.add_argument("--situation", required=True)
    p3.add_argument("--trigger", required=True)
    p3.add_argument("--body-sensation", required=True)
    p3.add_argument("--coping-attempt", required=True)

    args = parser.parse_args()

    if args.mode == "illustrate":
        print(
            generate_illustration_prompt(
                character=args.character,
                pose=args.pose,
                emotion=args.emotion,
                environment=args.environment,
                props=args.props,
                interaction=args.interaction,
            )
        )
    elif args.mode == "edit-image":
        print(
            generate_image_edit_prompt(
                character=args.character,
                pose=args.pose,
                camera_angle=args.camera_angle,
                prop_placement=args.prop_placement,
                ground_shadow=args.ground_shadow,
                background_layout=args.background_layout,
            )
        )
    else:
        print(
            generate_story_text(
                title=args.title,
                situation=args.situation,
                trigger=args.trigger,
                body_sensation=args.body_sensation,
                coping_attempt=args.coping_attempt,
            )
        )


if __name__ == "__main__":
    main()
