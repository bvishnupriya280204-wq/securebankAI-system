# SecureBank AI — final presentation build

SecureBank AI is a **PySide6 desktop prototype** for monitoring banking-style sign-in and file-access events. It is not connected to a bank's live systems.

This source package excludes local `.env` credentials and the local SQLite database. The application initializes its database in the user data directory on first launch. Configure SMTP credentials privately after extraction if email delivery is needed.

## What changed

- **Web-style overview:** clean page header and posture indicator, evenly aligned status pills, six existing KPI cards in one aligned KPI row, full-width activity charts, and two aligned panels for latest alerts and top risky accounts. All original overview metrics and charts remain.
- **Readable alert feed:** alert items wrap into multiple lines instead of forcing horizontal scrolling.
- **Profile layout:** Username, Full name, E-mail, Role appear in that order with matching field sizes and clear Save profile / Update password buttons.
- **Login page:** full-window bank-and-shield background, compact SecureBank AI header, centered translucent sign-in/register card, equal-width Customer/Staff/Admin portal selectors, aligned credential fields, and a small security footer. Contact Us links display securebank26@gmail.com and 180068 in the header. The login and role dashboards open maximized and remain the same size through sign-in and logout. The old side panel and project-demo label are removed.
- **Admin settings:** removed the Open data folder button. The active `.env` path is still displayed.
- **Automatic event emails:** live sign-ins, failed attempts, account registration, profile/password changes, sign-out/lockout, manual file activity, report exports, account administration, customer suspicious-activity reports, and alert resolution create automatic email notices and delivery history.
- **Risk routing:** suspicious sign-in alerts go to the account according to its alert threshold and enabled admins; HIGH risk can also go to `SB_SECURITY_EMAIL`. Suspicious file activity goes to admins/security, not the potentially involved account. This avoids notifying a person under investigation.
- **Import and simulator behavior:** CSV import sends one summary to the person who imported it, not one email per historical row. Synthetic simulator activity does not email simulated users; starting a test scenario can notify the admin who initiated it. Live manual events use the full notification pipeline.

## 1. Install and run (Windows, Python 3.14)

Extract the ZIP. Open Command Prompt in the extracted `SecureBankAI` folder and run:

```bat
py -3.14 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If `py -3.14` is not recognized, check the installed interpreters using `py -0p` and substitute the listed Python 3.14 executable. Before running, make a backup of `securebank.db`. Then start the app:

```bat
python main.py
```

## 2. Configure SMTP and account registration

For a source run, copy `.env.example` to `.env` beside `main.py`, then edit it:

```bat
copy .env.example .env
notepad .env
```

Example Gmail settings:

```env
SB_STAFF_CODE=your-private-staff-code
SB_ADMIN_CODE=your-private-admin-code
SB_SMTP_USER=your-sender@gmail.com
SB_SMTP_APP_PASSWORD=your-google-app-password
SB_SECURITY_EMAIL=your-security-team@example.com
```

Enable Gmail 2-Step Verification and create an App Password. Use the App Password, not your normal Gmail password. Keep `.env` private and do not put it in the ZIP. Restart the app after changing it. The current SMTP code uses Gmail over SSL; a bank's own SMTP relay would require adapting the sender configuration.

## 3. Enable each account's notifications

1. Log in as each customer, staff member, and admin; check **My Profile** and make sure that account has the correct email address.
2. In each role's **My Alerts / Notifications** page, enable **Send account activity and security notices to my e-mail**, then save.
3. Set **Suspicious-login alert threshold** to **MEDIUM and HIGH** if that account should receive both severities. Existing account preferences are preserved; accounts currently set to HIGH only need this changed manually if desired.
4. In **Admin → System & Notifications**, click **Send test e-mail to me + security team**. This is the SMTP check; the ordinary event emails are automatic after configuration.
5. Verify a successful login, a wrong-password attempt, a profile update, a manual file-access event, and a report export. Review **My Alerts → Notification history & delivery status** for the result.

The affected account receives its own routine notices. Admins/security receive suspicious-event alerts, not every other user's routine activity. A suspicious bulk-file event is deliberately withheld from the potentially involved account. Live notices have no cooldown, so many live actions can create many emails. Imported historical events do not each send an email.

## 4. Presentation and checks

Use the supplied database unchanged for the prepared demo records. Demonstrate the overview, role dashboards, notification preferences, one normal login, one suspicious login, a low-risk manual file event, and a high-volume file scenario. Keep `.env` private and use only data you are authorized to present.

Run the included checks from the project folder:

```bat
python -m compileall -q .
python smoke_test.py
```

Default ML metrics are based on synthetic bootstrap data and are demonstration values, not validated banking accuracy.

## 5. Optional EXE

With the virtual environment active, run `build_exe.bat`. The existing database is copied to `dist` and placed under `%LOCALAPPDATA%\SecureBankAI` on first launch. For the packaged app, the active `.env` is `%LOCALAPPDATA%\SecureBankAI\.env` (the Admin System & Notifications page displays this path). Do not bundle a real `.env` file.
