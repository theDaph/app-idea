# Oley + Suki App

A small production CLI that generates canon-locked outputs for the Oley + Suki SEL book universe.

## Run

```bash
python app.py illustrate \
  --character oley \
  --pose "sitting with paws tucked" \
  --emotion "nervous but hopeful" \
  --environment "cozy bedroom floor" \
  --props "blue blanket and storybook" \
  --interaction "looking up at Suki"
```

```bash
python app.py edit-image \
  --character suki \
  --pose "standing with tail curved" \
  --camera-angle "three-quarter eye level" \
  --prop-placement "toy block at front paws" \
  --ground-shadow "soft oval under body" \
  --background-layout "window left, bookshelf right"
```

```bash
python app.py story \
  --title "My Calm Breath" \
  --situation "I want a turn right now." \
  --trigger "The timer says I need to wait." \
  --body-sensation "My chest feels tight." \
  --coping-attempt "I put one paw on my heart and breathe slowly."
```

## Test

```bash
python -m unittest -v
```
