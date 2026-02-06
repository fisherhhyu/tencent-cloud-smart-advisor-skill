#!/bin/bash
# Package script to build .skill file from source

echo "Packaging Tencent Cloud Smart Advisor skill..."

# Check if packaging script exists
PACKAGER="../../skill-creator/scripts/package_skill.py"

if [ ! -f "$PACKAGER" ]; then
    echo "Error: Packaging script not found at $PACKAGER"
    echo "Please ensure OpenClaw is installed and the skill-creator is available."
    exit 1
fi

# Run packaging
python3 "$PACKAGER" .

if [ $? -eq 0 ]; then
    echo ""
    echo "✓ Skill packaged successfully!"
    echo ""
    echo "Output file: tencent-cloud-smart-advisor-skill.skill"
    echo ""
    echo "Install to OpenClaw:"
    echo "  cp tencent-cloud-smart-advisor-skill.skill ~/.openclaw/skills/"
    echo ""
    echo "Or system-wide installation:"
    echo "  sudo cp tencent-cloud-smart-advisor-skill.skill /usr/local/lib/node_modules/openclaw/skills/"
else
    echo ""
    echo "✗ Packaging failed. Please check the error messages above."
    exit 1
fi
