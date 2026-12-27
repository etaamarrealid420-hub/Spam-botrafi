AYAN SQUAD BOT
==============
Telegram: just send a UID (numbers only, no command needed).
Both servers invite at the same time: 5 rounds, 2 seconds apart, max 10 invites.
The same UID can be used again only after 1 hour. (Older timing notes below no longer apply.)
free game account, for 60 seconds. After 60 seconds it stops by itself - the
player does not have to come back to Telegram. During those 60 seconds the
invites keep coming even if the player already joined, so players with slow
phones (or who get kicked out of the game) can join again easily.

SETUP
-----
1. pip install -r requirements.txt
2. Make a Telegram bot with @BotFather and copy its token.
3. Open YOUR_UID_AND_PASSWORD.json:
     telegram_token           token from BotFather
     accounts                 game accounts (uid + pass), add as many as you want
     invite_interval_seconds  seconds between invites (default 1)
     auto_invite_seconds      how long one run lasts (default 60)
     uid_cooldown_seconds     after a run finishes, the same UID must wait this long (default 30)
     max_sessions_per_user    how many UIDs one Telegram user can run at once (default 3)
     active_window            how many accounts are kept ready in front of the line (default 7)
     prepare_step_seconds     wait after each squad packet while getting ready (default 1.2)
     login_mode               auto | main | alt
4. Start:  python main.py
5. Add the bot to your Telegram group (or use it in private chat).

HOW IT WORKS (ROLLING LINE)
---------------------------
All accounts log in and stay online, but they stand in a LINE (account 1 ... 60).
Only the first 7 accounts of the line ("active_window") are kept READY, each
sitting in its own 5-player squad. Everybody behind them just waits.

When a UID arrives:
  second 1 : account 1 invites -> leaves its squad -> goes to the END of the line
             and account 8 immediately starts getting ready
  second 2 : account 2 invites -> goes to the end, account 9 starts getting ready
  ...
  second 60: account 60 invites. After 60 seconds the run stops by itself.
The next UID continues with the next accounts of the line.
So the bot never stops after 3 invites: while the front ones invite, the next
ones are getting ready, and the used ones rebuild at the back.

An account needs about 3-4 seconds to get ready, so the window of 7 is enough
for 1 invite per second. If you ever see pauses, raise "active_window" to 10.
If there are very few accounts (for example only 3 online), pauses are
unavoidable because the same 3 accounts must rebuild before inviting again.
Use /status: "Ready in front of the line" should show about 4-7.

TELEGRAM COMMANDS
-----------------
<uid>          send only the UID  -> 1 invite/second for 60 seconds
/5 <uid>       same thing (old way still works)
/stop <uid>    stop early (the player himself can send it)
/stop          stop all runs you started
/status        accounts online / busy, running invites
/help

ADMIN ONLY (ids in "admin_ids" in the json)
/users                 numbered list of every user with his Telegram ID
/ban <id or @username>   block a user (also stops his running invites)
/unban <id or @username> allow him again
(you can ban a numeric ID even if that person never used the bot)

CHANNEL VERIFICATION
Everybody (except admins) must be a member of the channel set in "channel"
(default ayan_talha07) before the bot works. The bot sends a "Join Channel"
button and an "I've joined" button. The bot must be ADMIN of that channel.
Set "force_join": false to switch this off.
The user list and bans are saved in bot_users.json (keep this file when you
update the bot).

In groups: if the bot does not see messages, turn off "Group Privacy" in
@BotFather (Bot Settings -> Group Privacy -> Turn off).

IF ONLY A FEW INVITES GO OUT AND THEN IT PAUSES
-----------------------------------------------
That means only a few accounts are really online/ready. Check:
 - Telegram /status : shows "online", "ready" and WHY accounts are not online
   (login failed / server closed the connection / squad prepare failed).
 - Console: a line "[STATUS] online=X/60 ready=Y" is printed every 10 seconds.
 - If many accounts say "login failed": the login server may be refusing too
   many logins at once. Set "login_parallel" to 2 or 3 in the json and restart.


SECOND SERVER (optional)
------------------------
The same Telegram bot can use a second hosting that runs AYAN_SQUAD_WORKER
(separate zip, with its own 60 game accounts and NO Telegram part).
1. Start the worker on server 2 (see README in the worker zip).
2. Here, in YOUR_UID_AND_PASSWORD.json -> "remote_servers", put the worker's
   address in "url" (example: "http://12.34.56.78:8080"). "secret" is already
   filled and is the same one the worker uses.
3. Restart the bot. /status now shows both servers.
For every invite the bot takes a ready account from the server that has the most
ready accounts, so both servers work together. If server 2 is down the bot just
keeps working with this server alone.
