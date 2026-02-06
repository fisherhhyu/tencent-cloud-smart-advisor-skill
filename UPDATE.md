# Updating the Tencent Cloud Smart Advisor Skill

This guide explains how to update the skill to the latest version.

## Automatic Updates (Future Feature)

Currently, OpenClaw does not have automatic skill updates. You need to manually update skills by following the steps below.

## Manual Update Steps

### For Users Who Installed from `.skill` File

**Step 1: Download the latest `.skill` file**

Visit the [Releases page](https://github.com/fisherhhyu/tencent-cloud-smart-advisor-skill/releases) and download the latest `.skill` file.

**Step 2: Backup the old version (optional)**

```bash
# Backup the old skill file
mv ~/.openclaw/skills/tencent-cloud-smart-advisor-skill.skill \
   ~/.openclaw/skills/tencent-cloud-smart-advisor-skill.skill.backup
```

**Step 3: Replace the old file**

```bash
# Copy the new .skill file
cp /path/to/new/tencent-cloud-smart-advisor-skill.skill \
   ~/.openclaw/skills/
```

**Step 4: Restart OpenClaw**

You need to restart OpenClaw to load the updated skill:

```bash
# If running as a service
sudo systemctl restart openclaw

# Or manually
# Stop and start OpenClaw
```

Or trigger a skill reload (if supported by your installation).

### For Users Who Installed from Source (cloned repo)

**Step 1: Pull the latest changes**

```bash
cd /path/to/tencent-cloud-smart-advisor-skill
git pull origin main
```

**Step 2: Rebuild the `.skill` file**

```bash
# Rebuild
./build.sh
```

**Step 3: Update the skill**

```bash
# Backup old version
mv ~/.openclaw/skills/tencent-cloud-smart-advisor-skill.skill \
   ~/.openclaw/skills/tencent-cloud-smart-advisor-skill.skill.backup

# Copy new version
cp tencent-cloud-smart-advisor-skill.skill \
   ~/.openclaw/skills/
```

**Step 4: Restart OpenClaw**

Restart OpenClaw as described above.

## Update Script (Coming Soon)

We plan to provide an update script that will:

1. Check for the latest version
2. Download the new `.skill` file
3. Backup the old version
4. Install the new version
5. Restart OpenClaw

Example usage:
```bash
./update.sh
```

## Checking Your Current Version

To check which version of the skill you have installed, you can look at the SKILL.md file inside the `.skill` file:

```bash
# Extract and check
cd /tmp
unzip ~/.openclaw/skills/tencent-cloud-smart-advisor-skill.skill
cat tencent-cloud-smart-advisor-skill/SKILL.md | head -5
```

Or simply ask OpenClaw:
```
What version of the Tencent Cloud skill do you have installed?
```

## What's New in Each Version

Check the [Releases page](https://github.com/fisherhhyu/tencent-cloud-smart-advisor-skill/releases) for:
- 🚀 New features
- 🐛 Bug fixes
- 📝 Documentation updates
- 🔒 Security updates

## Rollback to Previous Version

If an update causes issues, you can easily rollback:

```bash
# Restore from backup
mv ~/.openclaw/skills/tencent-cloud-smart-advisor-skill.skill.backup \
   ~/.openclaw/skills/tencent-cloud-smart-advisor-skill.skill

# Restart OpenClaw
sudo systemctl restart openclaw
```

## Best Practices

1. **Always backup before updating** - Keep a copy of the old `.skill` file
2. **Read the release notes** - Check what's changed before updating
3. **Test in a safe environment** - Test updates in a non-production environment first
4. **Check compatibility** - Ensure your OpenClaw version supports the new skill features
5. **Report issues** - If you encounter problems, open an issue on GitHub

## Getting Help

If you need help updating:
- Check the [GitHub Issues](https://github.com/fisherhhyu/tencent-cloud-smart-advisor-skill/issues)
- Ask in the OpenClaw community
- Contact the skill maintainer
