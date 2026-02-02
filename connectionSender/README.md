
Here is the **exact same content** formatted as `instructions.txt` (plain text, no markdown formatting changes):

```
LinkedIn Connection Helper - Instructions
=========================================

Purpose
-------
Semi-manual tool to speed up sending LinkedIn connection requests safely.
It opens profiles + copies messages — YOU click Connect & Send manually.

Important Safety Rules (2025–2026)
-----------------------------------
- Keep MAX_DAILY_CONNECTIONS ≤ 10–12 (15 is pushing it)
- Never run every day — max 4–5 days/week
- Mix with real manual activity (likes, comments, views)
- If you see captcha / "unusual activity" / phone verification → STOP for at least 3–7 days
- Use on a warm/established account if possible
- This script is MANUAL-SEND ONLY → lowest risk version

How to Use
----------
1. Prepare contacts.csv (UTF-8, comma separated)
   Example:
   Name,Position,Company,PublicProfileURL
   Liam O'Shea,Account Solution Engineer,Salesforce,https://www.linkedin.com/in/...

2. (Optional) Change MAX_DAILY_CONNECTIONS in the script (lower = safer)

3. Run the script:
   python linkedin_connect.py
   (or python3 linkedin_connect.py on Linux/macOS)

4. For each person:
   - Firefox opens new tab with profile
   - Message is copied to clipboard
   - Script waits ~6–35 seconds
   - Switch to tab → Ctrl+V → click Connect / Send now
   - Press ENTER in terminal to continue

5. Script remembers processed rows (Processed column = 1)
   You can stop/restart anytime — no duplicates

After running
-------------
- Check My Network → Invitations → Sent (on LinkedIn)
- If pending invites > 400–600 → slow down a lot
- Backup contacts.csv before big runs

Troubleshooting
---------------
- Firefox not opening → make sure Firefox is installed and set as default for http/https
- Message not copying → install pyperclip: pip install pyperclip
- CSV not found → put contacts.csv in same folder as script

Stay safe — slow & steady wins on LinkedIn.
```

You can save it directly with:

```bash
cat > instructions.txt << 'EOF'
[ paste the entire block above here ]
EOF
```

or just copy-paste into a text editor and save as `instructions.txt`.

Let me know if you want any small wording tweak.