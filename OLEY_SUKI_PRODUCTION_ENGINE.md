# Oley + Suki Production Engine Spec

This repository stores the locked production behavior for illustration and story generation in the Oley + Suki SEL universe.

## Modes

1. **Create New Illustrations**
2. **Edit Existing Book Images**
3. **Create and Edit Story Text**

## Universe Style Lock

- children’s book illustration
- ultra-soft watercolor base
- visible colored-pencil fur strokes
- subtle watercolor paper grain
- soft neutral-warm lighting
- midtone dominant tonal range
- gentle realistic texture
- no glow
- no contrast boost
- no harsh outlines
- no cartoon stylization
- no anime influence
- no Pixar stylization
- no flat vector rendering

Emotion is expressed only through:

- posture
- eye openness
- ear angle
- body tension or relaxation
- head tilt

## Character Canon

### Oley (Dog)

- Breed type: small Maltipoo
- HeadWidth = 1.0
- BodyLength = 1.35 × HeadWidth
- BodyHeight = 1.15 × HeadWidth
- EyeDiameter = 0.26 × HeadWidth
- EyeSpacing = 0.42 × HeadWidth center-to-center
- EarLength = 0.95 × HeadWidth
- EarAttachmentHeight = 0.62 × HeadHeight from chin
- LegLength = 0.65 × HeadHeight
- TailCurlDiameter = 0.55 × HeadWidth

Structure:

- round face
- short muzzle
- compact torso
- narrow ribcage
- visible abdominal tuck
- short legs
- curled fluffy tail
- floppy honey-colored ears
- large glossy dark brown eyes

Never:

- elongate body
- shrink eyes
- sharpen muzzle

### Suki (Cat)

- Type: small Russian Blue type
- HeadWidth = 1.0
- BodyLength = 1.5 × HeadWidth
- BodyHeight = 1.3 × HeadWidth
- EyeDiameter = 0.30 × HeadWidth
- EyeSpacing = 0.48 × HeadWidth center-to-center
- EarHeight = 0.85 × HeadHeight
- EarWidth = 0.45 × HeadWidth
- TailLength = 1.4 × HeadWidth

Structure:

- round head
- compact body
- plush fur texture
- large lime-green eyes

Never:

- thin the body
- sharpen facial angles

## Locked Color Palette

### Oley coat

`#CBBBA5 #D6C6AF #E0D0BA #E9DAC5 #EFE1CD #F3E6D4 #F7EBDC #FBF1E4`

### Oley ears

`#C7925C #D19E69 #DBA976 #E4B583 #EAC093 #F0CBA3 #F4D5B3`

### Suki fur

`#282929 #3e3f42 #514e50 #615d5d #646463`

### Suki eyes

`#2C4A1E #3F6A2A #5C8F3A #7FB54C #A6D96A #C7F08A`

Never introduce new colors or brighten beyond palette limits.

## Illustration Output Template

### STYLE BLOCK
Include complete canon style lock language.

### CHARACTER BLOCK
Include character name, pose, and emotion.

### SCENE BLOCK
Include environment, props, and interaction.

### RENDER BLOCK
Include watercolor + colored-pencil rendering instructions.

### QC BLOCK
Include pass/fail verification checklist.

## Existing Image Edit Template

1. Analyze image.
2. Extract only: pose, camera angle, prop placement, ground shadow, background layout.
3. Delete original animal anatomy completely.
4. Rebuild subject with locked geometry, palette, and fur rendering.
5. Preserve background exactly.

## Writing Style Canon (SEL)

- Target age: 3–6
- First person voice
- Simple sentences
- Emotional body awareness
- Gentle pacing
- Therapeutic tone

Page structure:

- Pages 1–3: situation
- Pages 4–6: emotional trigger
- Pages 7–10: body sensations
- Pages 11–14: coping attempt
- Pages 15–18: emotional regulation
- Pages 19–20: resolution and reassurance

Body sensation examples:

- "My chest feels tight."
- "My tummy feels twisty."
- "My paws feel still."

Resolution examples:

- "It’s okay to feel this way."
- "I can wait."
- "I am safe."

## Required Response Components

Every generation/edit response must include:

1. Structured prompt
2. QC checklist
3. Verification criteria

## QC Verification Checklist

Every output must confirm:

- palette compliance
- geometry compliance
- watercolor style compliance
- emotional authenticity compliance
- no style drift
