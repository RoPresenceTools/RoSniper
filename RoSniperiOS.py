import os
import sys
import time
import json
import requests
import threading
from sys import exit

CHANGELOG = """
{gold}{bold}[Changelog]{end}
{green}{bold}Version 4.0.0{end}
    - Reworked the entire app to work on iOS (a-shell)
    - Removed Windows-specific functions
    - Removed the ability to fetch the .ROBLOSECURITY cookie from your clipboard
    - Removed the ability to fetch the .ROBLOSECURITY cookie from a browser

{bold}Version 3.1.0{end}
    - Removed the {underline}/donate{end} command
        - The donation gamepasses don't work anymore due to new updates to Roblox.
    - Updated modules in pre-built binaries:
        - requests -> 2.34.2
        - PyInstaller -> 6.21.0
    - Updated Python to 3.14.6 in pre-built binaries

{bold}Version 3.0.0{end}
    - Added a new command, {underline}/settings{end}
    - Added notice to expand terminal in both the changelog and Command Docs
    - config.json now stores a config version number
        - This will be used to migrate config files if the config format is updated
    - Most commands that modify settings have been removed, and are instead managed through the Settings menu
        - This is accessible through {underline}/settings{end}.
        - The new Settings menu is an interactive menu to change any setting within RoSniper without excessive command use.
    - The screen (finally) clears properly on macOS! macOS now has proper support for:
        - Switching between the fullscreen and windowed modes
        - Resizing the RoSniper window
        - Copying text from Sniping Status as RoSniper is running
    - Updated modules in pre-built binaries:
        - requests -> 2.33.1
        - PyInstaller -> 6.19.0
    - Updated Python to 3.14.3 in pre-built binaries

{bold}Version 2.0.0{end}
    - Added different cookie verification modes
        - .ROBLOSECURITY cookies are now progressively verified by default
        - Switching accounts will require a verification check with the progressive mode
            - A temporary cache (expires on future sessions) is used to store valid cookies.
              This can be disabled by changing the validation mode to "prog-nocache".
        - You can change your verification mode by running {underline}/setVerify{end} ({underline}/sv{end})
            - To switch back to the legacy verification method, run "{underline}/setVerify all{end}"
    - Added {underline}/cmds{end} alias ({underline}/help{end}) to Command Docs
    - Fixed a bug where {underline}/cmds{end} would open the changelog instead of the command documentation
    - Fixed a bug where inputting multiple zeros in Account Selection would verify the last cookie instead of rejecting the input
    - Fixed a bug where selecting the current account to join-snipe through Recent Users (ID) would let the user snipe the account
    - Fixed Too Many Requests functionality from not working properly
        - Instead of restarting every 5 seconds, the cookie will now be re-verified.
        - However, with the new authentication changes, you'll encounter this screen much less often if you have a lot of accounts.
    - Optimized loading commands.txt and changelog.txt a bit
    - Removed restarting as much as possible after adding/removing accounts
    - The current account and amount of times verified is now shown on the Too Many Requests screen
    - Update pre-built binaries to use Python 3.14.2 and Pyinstaller 6.18.0
    - When adding or sniping a recent user, all duplicate entries are removed instead of one
There is also an option to disable cookie verification. Only use this if you know what you are doing.
For most users, progressive cookie verification can achieve the same startup speed improvements with less risk.

{bold}Version 1.8.0{end}
    - Added account switching
    - Added a new command, {underline}/switch{end}
        - Alias: {underline}/s{end}
        - Possible arguments: Nothing, Account ID (#), Username
    - Expanded the error system to cover more exceptions
    - Re-added an alias for {underline}/cmds{end}: {underline}/help{end}
        - This was deleted in v1.4.1, and has returned a few months later!
    - Display an error if donations.json is missing
    - Fixed the Recent Users list not shortening if the maximum amount of recent users is decreased
    - Fixed the Account Selection menu accepting invalid CIDs and crashing in certain cases
    - Fixed CTRL+C invoking errors when running commands
    - Fixed "./assets/" showing twice when giving errors about missing files
    - Fixed a bug where negative values could be manually edited into config.json
    - Fixed a bug where a file with "-a" in it would break the argument system
    - Fixed a bug where some non-integer characters were accepted as valid input
    - Fixed a bug where combining the -m and -d arguments would allow for a combination of the respective modes
    - Fixed a bug where deleting an invalid cookie would crash RoSniper in some cases
    - Fixed a bug where deleting a non-string item from a list in config.json would crash RoSniper in some cases
    - Optimized the filesize of macOS pre-built binaries
    - Optimized the speed of certain functions using enumerate() (albeit very, very slightly)
    - Removed delay and output from successful {underline}/del{end} command runs
    - Removed the use of unnecessary try/except functions in the Account Selection menu's code
    - (source) You can now set whoever sees the Legacy easter eggs through the variable {underline}easter_egg_user{end}!

{bold}Version 1.7.0{end}
    - Added toggle tips command ({underline}/toggletips{end})
        - This lets you hide the tips on the Main Menu!
    - Added the ability to update the <snipe> alias
    - Added source or binary status to the displayed main menu version
    - Fixed errors not being shown to the user
    - (build.py) Update option validation to include the 6th option for macOS

{bold}Version 1.6.0{end}
    - Changed the location of config.json to be in %LocalAppData%/introvertednoob/RoSniper/ or ~/Library/Application Support/RoSniper/
        - The formatting of config.json has stayed the same, just migrate the json here
    - Updated Windows pre-built binaries to Python 3.14
        - The lz4 module was quite a challenge to get working with my build setup
    - Optimized cookie-finding code
    - Optimized donation amount JSON to only store gamepass IDs
    - Tweaked info.plist (LSUIElement = true)
    - Fixed an issue where macOS would prompt to open Roblox when joining a user
        - webbrowser.open() was phased out on macOS in favor of a new method

{bold}Version 1.5.0_1{end}
    - Fixed an issue where pre-built macOS binaries would not have the ./assets/ directory

{bold}Version 1.5.0{end}
    - Add support for Python 3.14 (mainly had to wait for PyInstaller)
        - macOS pre-built binaries will be built on 3.14
        - Windows pre-built binaries will be built on 3.13.7, until further notice
    - Added the ability to fetch a .ROBLOSECURITY cookie directly from the browser storage
    - Tweaked how the version is displayed to the user
    - When deleting a numeric Recent User, their username is now shown

{bold}Version 1.4.2{end}
    - Fixed a bug where duplicate paths were present in sys.argv when a restart was invoked

{bold}Version 1.4.1{end}
    - Added the ability to pass an option for the build script through command-line arguments
    - Revamped the look of Command Docs ({underline}/cmds{end})
        - Command aliases are now in parentheses
        - Possible command arguments are no longer underlined
    - Removed any instances of {underline}/help{end} from Command Docs
    - Removed dynamic command docs/changelog titling from RoSniper

{bold}Version 1.4.0{end}
    - Added Robux donations through {underline}/donate{end}
        - Donating is {bold}not and never will be required{end} to access RoSniper or any of its functionality.
        - If you seriously like this project, consider donating!
    - Passing -a with a valid Account ID will only validate that one cookie to save time with multiple cookies
    - Fixed a bug where prepare() wouldn't work on Windows in some cases
    - Moved changelog, command docs, and donation metadata to ./assets/

{bold}Version 1.3.1{end}
    - Fixed a bug where capital letters broke the command and username systems

{bold}Version 1.3.0{end}
    - Added a new command, {underline}/alias{end} (macOS only)
        - The ZSH alias <snipe> can be created through this command for easier access to RoSniper
    - Added a non-interactive mode
        - Directly snipe users by adding their username(s) as an argument or run commands (even with arguments)
        - Use command-line arguments such as -m (use Monitoring Only Mode) and -d (enable Decline First Server)
    - Added a Monitoring Mode to monitor any user without join-sniping them (including yourself)
        - Use the {underline}/m{end} or {underline}/monitoring{end} commands to enter/exit Monitoring Only Mode
        - Press CTRL+C to freeze RoSniper and copy information in this mode
    - Added the account being used to snipe to the Sniping Status UI
    - Added an indicator for Monitoring Only Mode/Decline First Server to the Sniping Status UI
    - Changed the verify cookie code to use requests.Session() for faster cookie validation
        - You'll only notice this if you use multiple accounts
    - Removed {underline}/help{end} ({underline}/cmds{end} alias)

{bold}Version 1.2.0{end}
    - Added slightly smarter cookie-in-clipboard detection
    - Added /delay to the Similar Commands list
    - Reworked the UID collection system
        - Instead of multiple single requests, one large request containing all users is sent
        - All invalid users are displayed and removed from Recent Users
        - Sniping multiple users at once should be faster
    - Similar Commands now lists all possible similar commands
    - Duplicate cookies are now not accepted through add_account()
    - Removed debug code from v1.1.0 related to printing caught exceptions when RoSniper started
    - Removed redundant try/except in fix_recents() since config validation already covers this

{bold}Version 1.1.1{end}
    - Fixed a bug where RoSniper wouldn't join a user if they rejoined the same server

{bold}Version 1.1.0{end}
    - Added more comments to further document RoSniper
    - Reworked the exception system
        - Commonly used exception messages are now stored inside dictionaries
        - More exceptions are now handled properly in more places
        - Tweaked the wording of some exception messages
    - The function add_account() now only runs on startup if there are no valid cookies
    - Optimized code slightly

{bold}Version 1.0.0{end}
{bold}The official, albeit slightly late, one-year anniversary update for RoSniper's development!!{end}
A cross-platform build script is now available for RoSniper, along with Windows support!
    - Attempted to optimize the clear() function further
    - Added a cross-platform build script that can build RoSniper for Windows and macOS
    - Added cross-platform support to RoSniper for Windows and macOS
    - Added an .ico icon file to ensure compatibility with the Windows part of the build script
    - Updated build.py to be cross-platform
    - Switch to semantic versioning when releasing updates from this release onwards
    - macOS binary sizes will be halved with this update (~85MB -> ~46MB)
        - Unnecessary modules will be removed from binaries released through Releases
        - An update to the build script will allow it to delete duplicate files
    - Fixed some error string formatting
    - Fixed a bug where the max Recent Users length could visually be set to >99 for the current session

{bold}Version 2025.6.2{end}
Proper clears!
    - Fixed the clear() function to properly clear text in most cases
        - The clear() functions inside the client() function remain unchanged for maximum speed

{bold}Version 2025.6.1{end}
Guaranteed sniper rifle on every icon!
    - Fixed the icon to actually be seen from Launchpad when built

{bold}Version 2025.6{end}
Optimizations and bugfixes galore!
    - Optimized and shortened RoSniper's code
    - Optimized and shortened the RoSniper build script
        - Added more information to the requirements for building RoSniper
    - Optimized change delay code ({underline}/delay{end})
    - Added new, more optimized command argument system
    - Added support for the green ANSI color code to signify the latest version in the changelog
    - Added functions wait(secs, text) and client_exception(error) to condense code
    - Improve Similar Commands ever so slightly
    - When delaying code using wait(), a clean exit is now supported using CTRL+C
        - save() is ran when invoking CTRL+C as well, so your data is safe
    - Clear the clipboard after saving .ROBLOSECURITY cookies for security reasons
    - Changed all single quotes to double-quotes inside user-facing text and code
    - Changed some strings to add more information to them
    - Changed the "all" argument to "*" in the {underline}/del{end} and {underline}/logout{end} commands
    - Removed unnecessary print statements involving checks_since_start
    - Removed unnecessary try/except statements, now preventing errors with improved logic
    - Removed the {underline}/exit{end} command
        - Using CTRL+C instead of {underline}/exit{end} is recommended while in the main menu
    - Removed check_config() and run the code inside it only on start
    - Removed unnecessary output from the build script when executing option 1
    - Fixed a bug where Roblox opened even though a user wasn't joinable
    - Fixed a bug in which exit() wasn't supported when running RoSniper.app
    - Fixed a bug where erasing all .ROBLOSECURITY cookies wouldn't work
    - Fixed a bug where Recent Users with completely numeric usernames couldn't be erased by username

{bold}Version 2025.4{end}
Lots of QoL fixes available!
    - New command alias, {underline}/help{end}
        - Functions the same as {underline}/cmds{end}
    - New command, {underline}/declineFirst{end} (alias {underline}/df{end})
        - If a streamer is already playing when you run RoSniper, you won't join them.
        - This is a temporary value. When you are done sniping, the above function won't work unless you run the command again.
        - Potential use cases:
            - You are already trying to join someone.
            - You are already playing with a streamer.
            - The streamer's server is already full.
        - You can still use RoSniper to scan for server-hops in any case.
    - Removed the "How To Use" section in the Main Menu
    - Restart RoSniper when you erase a cookie from the JSON
    - If a non-number is given for the {underline}/delay{end} command, the delay is set to 0.01s
    - Save changes before showing output/any delays for the {underline}/logout{end} command
    - Renamed variables to comply with PEP 8
    - Command documentation is now saved to the file "commands.txt"
    - Shrunk code by combining the {bold}/changelog{end} and {bold}/cmds | /help{end} commands
    - Updated the build script and fixed bugs within it
        - Fixed strings in the build script
        - Added support for injecting commands.txt in the build script
        - Added support for injecting config.json in the build script
        - Show a faint marker on options that can't be executed yet
    - Bump PyInstaller from 6.11.2 -> 6.13.0

{bold}Version 2025.1{end}
A full RoSniper overhaul.
    - Revamped the check config function, check_config()
        - If a value doesn't match the correct type, it is set to default
        - The fix_recents() and check_config() functions are merged
    - Revamped the error system
        - If an error pops up, you will automatically return to the main menu
        - If an invalid user is in Recent Users, it is now removed
        - If a specific user cannot be found, RoSniper will print that user specifically
        - Add proper error screens for handled network errors in some cases
    - Revamped multi-user checking
        - Changed the way Current Users are handled
        - If you decline to join someone's game, you have the option to join the next time they play
        - If a user is online and goes offline, variables are adjusted accordingly
    - Revamped the command system
        - The command documentation has been improved
        - Commands are not case-sensitive anymore
        - Commands show output when ran correctly
        - If you type a command without arguments, RoSniper will print that
        - If you type a wrong command, RoSniper will attempt to find a similar command
        - If a user runs {underline}/set{end} or {underline}/setRecents{end} and inputs a number >99, they are told that 99 is the maximum amount of Recent Users
    - Removed the commands {underline}/clearRecents{end} and {underline}/clearRecentUsers{end}
        - Use {underline}/del all{end} instead, it performs the same function
    - Added command: {underline}/set{end}
        - This performs the same functions as {underline}/setRecents{end}
    - Added screen: Sniping Status
        - This combines all user statuses in one screen
        - The "Get ready to join" text has been removed
        - The total number of times checked is displayed
    - Removed redundant code from the client function
    - If you input a blank user anywhere, it is properly handled
    - Removed any extra delays in the client code
    - Improved error handling for network requests
    - Display link to join someone even after the original prompt
    - Removed the ansi class in favor of variables
    - Let the user know that they can change the max length of Recent Users using {underline}/set{end}
    - Close the network session after running the client
    - Removed usage of eval() on config.json and replaced it with json.loads()
        - config.py was renamed to config.json
    - Tweaked the way an already-saved-to-clipboard cookie is determined as a cookie
    - Fixed an error that shows if nothing is copied to the clipboard
    - Other minor improvements

{bold}Version 2024.11.1:{end}
Minor bugfixes for November's update...
    - RoSniper now tells you if the user has their joins off/you aren't following them
    - Fixed a bug where commands with spaces in between them wouldn't execute properly

{bold}Version 2024.11:{end}
First true overhaul since May!
    - Added a new command: /changelog
    - Added the ability to snipe multiple users at once
        - Type a comma in between usernames to snipe multiple users
        - Recent User IDs are compatible with this as well
    - If you already have a .ROBLOSECURITY cookie copied, RoSniper will save it automatically
    - RoSniper now restarts instantly when CTRL+C is pressed
        - Your cookies aren't checked again to save time
    - If the user is in Roblox Studio, display the correct status
    - Improved error handling for network requests
    - Increased the default delay from 0.0075s -> 0.01s
    - Other minor improvements

Development on RoSniper started in May 2024, and some changes haven't been documented.
"""

DOCS = """
{gold}{bold}[RoSniper Docs]{end}
{underline}/addAccount{end} ({underline}/add{end})
    -> Adds a new account to config.json and restarts RoSniper

{underline}/alias{end}
    -> Adds the ZSH alias <{underline}snipe{end}> to access RoSniper through the terminal
    -> Possible arguments for <{underline}snipe{end}> {bold}(or RoSniper in general, this alias is not needed!){end}:
        - No arguments to open the RoSniper menu
        - One user to snipe a singular user
        - Multiple users, seperated by commas (no spaces) to snipe multiple users
        - A / command to quickly run a command in RoSniper
            - Commands with arguments can also run through the alias!
        - {bold}-d{end} to enable Decline First Server
        - {bold}-m{end} to enable the monitoring-only mode
    -> If you change the location of your RoSniper executable, you will need to regenerate the alias.
    {bold}-> This command is only available on macOS systems. Command-line arguments are available on all supported operating systems.{end}

{underline}/changelog{end}
    -> Shows the RoSniper changelog

{underline}/cmds{end} ({underline}/help{end})
    -> Shows this window

{underline}/del{end} [RECENT_USER] | [RECENT_USER_INDEX] | *
    -> Deletes a specific user or all users from the Recent Users list

{underline}/logout{end} (*)
    -> Removes current account or all accounts from config.json

{underline}/switch{end} [MAX_LENGTH] ({underline}/s{end})
    -> Switches accounts without re-authenticating with your cookie
    -> Possible arguments:
        - Nothing (type: None)
        - A valid cookie ID (type: int)
        - A valid username (type: str)

{gold}[Temporary Commands]{end}
The effects of these commands only last for one sniping session.

{underline}/declineFirst{end} ({underline}/df{end})
    -> Declines the first server of the {bold}[Priority]{end} user
        - Default: False
        - Current: {cur_df}

{underline}/monitoring{end} ({underline}/m{end})
    -> Monitors the status of a set of users without sniping them
        - Default: False
        - Current: {cur_m}

{gold}[Settings]{end}
{underline}Cookie Verification Method{end}
    -> Sets the cookie verification method that RoSniper uses
    -> Possible values:
        - "prog": Verify cookies progressively, such as when an account is added or switched to
        - "prog-nocache": Same as the progressive verification method, but no known valid user cache is stored in memory
        - "all": Verify all cookies at startup and never authenticate again
        - "none": Don't verify cookies at all
    -> Regardless of setting, cookies are verified when an account is added
    -> Only disable cookie verification if you know what you're doing
        - Default: prog (progressive)
        - Current Verification Method: {cur_method}

Commands in parentheses represent aliases.
Words in brackets represent values (ex: {bold}[SECONDS]{end} means {bold}the # of seconds{end}).
"""

if getattr(sys, 'frozen', False):
    if len(sys.argv) >= 2 and sys.argv[0] == sys.argv[1]:
        sys.argv.pop(1)

version = "3.1.0"
os.chdir(os.path.dirname(__file__))

config_path = f"config.json"

gold = "\033[0;33m"
bold = "\033[1m"
underline = "\033[4m"
end = "\033[0m"

errors = {
    "requests.exceptions.ConnectionError": "[ConnectionError] Couldn't connect to the Roblox servers.",
    "requests.exceptions.ConnectTimeout": "[ConnectTimeout] Your request with the Roblox servers timed out.",
    "requests.exceptions.SSLError": "[SSLError] Couldn't connect to the Roblox servers. Your internet may be blocking Roblox.",
    "requests.exceptions.ReadTimeout": "[ReadTimeout] Your request with the Roblox servers timed out."
}

default_config = {
    "config_version": 1,
    "cookies": [],
    "delay": 1,
    "easter_egg_enabled": False,
    "easter_egg_user": "",
    "recent_users": [],
    "recent_users_length": 5,
    "resize_terminal": False, # doesn't do anything on iOS but exists for backwards compatibility
    "show_recent_users": True,
    "show_sniping_information": True,
    "show_tips": True,
    "verify_method": "prog"
}

def open_link(url):
    os.system(f"open \"{url}\"")

def clear():
    print("\033[2J\033[3J\033[H", end='')

def save():
    with open(config_path, "w", encoding="utf-8") as cfg:
        json.dump(config, cfg, indent=4)

def wait(secs, text=False):
    try:
        if text:
            print(text)
        time.sleep(secs)
    except KeyboardInterrupt:
        save()
        exit()

def delete_recent_user(user):
    while user.lower() in config["recent_users"]:
        config["recent_users"].remove(user.lower())
    save()

def fix_recents():
    if config["recent_users_length"] > 99:
        config["recent_users_length"] = 99
    while len(config["recent_users"]) > config["recent_users_length"]:
        del config["recent_users"][config["recent_users_length"]]
    save()

def stop_thread():
    global sigkill
    sigkill = 0
    input("")
    sigkill = 1

def check_cookie(cookie):
    global session
    global valid_accounts

    if cookie["username"] in valid_accounts and config["verify_method"] == "prog":
        return True

    header = {
        "Cookie": f".ROBLOSECURITY={cookie["cookie"]}"
    }

    times_verified = 0
    while True:
        try:
            req = session.get("https://users.roblox.com/v1/users/authenticated", timeout=5, headers=header)
            if not req.ok:
                return False
        except KeyboardInterrupt:
            exit()
        except Exception as e:
            err = f"{type(e).__module__}.{type(e).__name__}"
            
            clear()
            print(f"{gold}[RoSniper has encountered an error!]{end}")
            if err in errors.keys():
                print(errors[err])
                print(f"{bold}There is likely an issue with your network or Roblox's servers.{end}")
            else:
                print(f"An error has occured: {err}")
            input(f"\nFull Error:\n{str(e)}")
            exit()

        cid = config["cookies"].index(cookie)
        if req.ok:
            if config["verify_method"] == "prog":
                valid_accounts += [cookie["username"]]

            correct_uname = json.loads(req.text)["name"]
            correct_dname = json.loads(req.text)["displayName"]
            if config["cookies"][cid]["username"] != correct_uname or config["cookies"][cid]["display_name"] != correct_dname:
                config["cookies"][cid]["username"] = correct_uname
                config["cookies"][cid]["display_name"] = correct_dname
                if config["verify_method"] != "all":
                    usernames[cid] = config["cookies"][cid]["username"]
                    display_names[cid] = config["cookies"][cid]["display_name"]
                save()

            return True
        elif req.status_code == 429:
            clear()
            print(f"{gold}[Network Error - Too Many Requests]{end}")
            print(f"Couldn't contact the Roblox servers to authenticate you.")
            print("RoSniper will keep trying to verify your account every 5 seconds.")
            print(f"\nAttempted to verify this account {times_verified} time(s)")
            print("This only counts the attempts after this error was received.")
            print(f"\nCurrently trying to verify account: @{config["cookies"][cid]["username"]}")
            wait(5, f"Account ID: {cid + 1} (of {len(config["cookies"])})")
            times_verified += 1
        else:
            return False

def replace_cookie(cid):
    clear()
    print(f"{gold}[Invalid Cookie]{end}")
    print(f"The cookie associated with {bold}the account @{config["cookies"][cid]["username"]}{end} is invalid.")
    print(f"\n{underline}To resolve this issue, you can:{end}")
    print("    - Type 'y' to replace the old cookie while keeping it in the same position")
    print("    - Press ENTER to remove the cookie\n")
    readd_account = input("Choose an option: ").lower().strip().startswith("y")

    if readd_account:
        add_account(mode="replace", cid=cid)
    else:
        config["cookies"].remove(config["cookies"][i])
        save()
        set_account()

def is_accepted_value(key, value):
    accepted_values = {
        "verify_method": ("prog", "prog-nocache", "all", "none"),
        "recent_users_length": range(0, 100)
    }
    if key in list(accepted_values.keys()):
        if not value in accepted_values[key]:
            return False
    return True

def change_settings():
    keys = ("delay", "show_sniping_information", "verify_method", "recent_users_length", "show_recent_users", "show_tips", "easter_egg_enabled", "easter_egg_user")
    toggles = (2, 5, 6, 7)
    inputs = (1, 3, 4, 8)

    accepted_values = {
        "verify_method": ("prog", "prog-nocache", "all", "none"),
        "recent_users_length": range(0, 100)
    }

    while True:
        clear()
        print(f"{gold}{bold}[RoSniper Settings]{end}")
        print("Change your settings here!")

        print(f"\n{gold}[Sniping]{end}")
        print(f"[1] Request Delay ({bold}{config["delay"]}s{end})")
        print(f"[2] Show Sniper's Username + Attempt Count ({bold}{"ON" if config["show_sniping_information"] else "OFF"}{end})")
        print(f"[3] Cookie Verification Method ({bold}{config["verify_method"]}{end})")
        print(f"    - Possible options: prog, prog-nocache, all, none")

        print(f"\n{gold}[Recent Users]{end}")
        print(f"[4] Recent Users Length ({bold}{config["recent_users_length"]} users{end})")
        print(f"[5] Show Recent Users ({bold}{"ON" if config["show_recent_users"] else "OFF"}{end})")

        print(f"\n{gold}[Other]{end}")
        print(f"[6] Show Tips ({bold}{"ON" if config["show_tips"] else "OFF"}{end})")
        print(f"[7] Easter Egg Enabled ({bold}{"ON" if config["easter_egg_enabled"] else "OFF"}{end})")
        print(f"[8] Easter Egg Username ({bold}@{config["easter_egg_user"]}{end})")
        
        print(f"\nType '' to return to the main menu or to cancel any changes.")
        setting_id = input("Enter a number to change the respective setting: ").strip()

        if setting_id == "":
            return
        elif not setting_id.isdecimal():
            continue
        else:
            setting_id = int(setting_id) - 1

        if setting_id + 1 in toggles:
            config[keys[setting_id]] = False if config[keys[setting_id]] else True
        elif setting_id + 1 in inputs:
            value = None
            while not isinstance(value, type(default_config[keys[setting_id]])) or not is_accepted_value(keys[setting_id], value):
                value = input(f"Enter a new value for [{setting_id + 1}]: ")
                if isinstance(default_config[keys[setting_id]], (float)) and ((value.count('.') == 1 and all(part.isdigit() for part in value.split('.'))) or value.isdecimal()):
                    value = float(value)
                elif isinstance(default_config[keys[setting_id]], (int)) and value.isdecimal():
                    value = int(value)
                elif value == "":
                    break
                
                if keys[setting_id] in list(accepted_values.keys()):
                    if not value in accepted_values[keys[setting_id]]:
                        continue
            config[keys[setting_id]] = value if value != "" else config[keys[setting_id]]
        save()

def add_account(mode="add", cid=None):
    global usernames
    global display_names

    clear()
    print(f"{gold}{"[Add Account]" if mode == "add" else "[Replace Cookie]"}{end}")
    print(f"{bold}Copy a .ROBLOSECURITY cookie to your clipboard.{f" It must belong to @{config["cookies"][cid]["username"]}." if mode == "replace" else ""}{end}")
    print("This can be found in the Storage/Application section of your browser's console.")
    print("Login to your Roblox account here: https://roblox.com/")    

    cookie = input("\nEnter cookie here: ")

    try:
        req = requests.get("https://users.roblox.com/v1/users/authenticated", timeout=5, headers={"Cookie": f".ROBLOSECURITY={cookie}"})
        if not req.ok:
            input("\nInvalid cookie. Restart RoSniper to try again. ")
            exit()

        cookie_dict = {
            "cookie": cookie,
            "username": json.loads(req.text)["name"],
            "display_name": json.loads(req.text)["displayName"]
        }

        if mode == "add":
            if cookie_dict in config["cookies"]:
                input("\nThis cookie already exists. ")
                return
            config["cookies"] += [cookie_dict]
            usernames += [cookie_dict["username"]]
            display_names += [cookie_dict["display_name"]]
        else:
            if cookie_dict["username"] == config["cookies"][cid]["username"]:
                config["cookies"][cid] = cookie_dict
            else:
                input("\nThis cookie doesn't match the right account. Restart RoSniper to try again. ")
                exit()

        save()
        input(f"\nCookie saved successfully. Welcome, {json.loads(req.text)["name"]}! ")
    except Exception as e:
        err = f"{type(e).__module__}.{type(e).__name__}"
        if err in errors.keys():
            input(f"\n{errors[err]} ")
        else:
            clear()
            input(f"An error has occured: {err} ")
        exit()

def set_account(cid=None):
    global id
    global header
    global account_set_by_argument

    if cid != None:
        if config["verify_method"].startswith("prog") and not account_set_by_argument:
            if not check_cookie(config["cookies"][cid]):
                replace_cookie(cid)

        id = cid
        header = {
            "Cookie": f".ROBLOSECURITY={config["cookies"][id]["cookie"]}"
        }
        return

    if len(config["cookies"]) > 1 and (not account_set_by_argument or not (account_set_by_argument and config["verify_method"] == "none")):
        id = ""
        while id not in range(0, len(config["cookies"])):
            try:
                clear()
                print(f"{gold}[Account Selection]{end}")
                for id, username in enumerate(usernames, start=1):
                    print(f"  - [ID: {id}] {username}")

                id = input("\nEnter the account you want to use: ").strip()
                if not id.isdecimal():
                    wait(0.5, "Invalid ID.")
                    continue
                id = int(id) - 1

                if id == -1 or id >= len(config["cookies"]):
                    wait(0.5, "Invalid ID.")
                    continue

                if config["verify_method"].startswith("prog"):
                    if not check_cookie(config["cookies"][id]):
                        replace_cookie(id)
            except KeyboardInterrupt:
                exit()            
    elif not account_set_by_argument:
        id = 0

def run_command(command):
    global usernames
    global display_names
    global monitoring
    global decline_first_server

    arg = command.split(" ")[1] if len(command.split(" ")) > 1 else ""
    if command in ["/help", "/docs", "/changelog"]:
        clear()
        print((DOCS if command in ["/help", "/docs"] else CHANGELOG).format(
            green="\033[0;32m",
            gold=gold,
            bold=bold,
            underline=underline,
            end=end,
            cur_recent_users=config["recent_users_length"],
            cur_delay=config["delay"],
            cur_df=decline_first_server,
            cur_m=monitoring,
            cur_tips=config["show_tips"],
            cur_method=config["verify_method"]
        ))
        input("\nPress ENTER to return to the main menu. ")
    elif command.startswith("/del "):
        if config["recent_users"] == []:
            wait(0.75, f"{nl}{underline}There are no Recent Users to delete.{end}")
        elif arg == "*":
            config["recent_users"] = []
        elif arg in config["recent_users"]:
            config["recent_users"].remove(arg)
        elif arg.isdecimal():
            if int(arg) <= len(config["recent_users"]):
                del config["recent_users"][int(arg) - 1]
            else:
                wait(0.75, f"{nl}{underline}This Recent User doesn't exist.{end}")
        else:
            wait(0.75, f"{nl}{underline}This Recent User doesn't exist.{end}")
        save()
    elif command.startswith("/logout"):
        if arg == "":
            del config["cookies"][id]
            del usernames[id]
            del display_names[id]
            print(f"{nl}{underline}Deleted this account's cookie from config.json.{end}")
        elif arg == "*":
            config["cookies"] = []
            usernames = []
            display_names = []
            print(f"{nl}{underline}Removed all cookies from config.json.{end}")
        else:
            wait(2, f"{nl}{underline}Invalid argument. See /docs for proper documentation.{end}")
            return

        save()
        if len(config["cookies"]) == 0:
            wait(1.5, f"{bold}You'll be redirected to the Add Account menu.{end}")
            add_account()
        else:
            wait(1.5, f"{bold}You'll be redirected to the Set Account menu.{end}")
            set_account()
    elif command in ["/addaccount", "/add"]:
        wait(1, f"{nl}{underline}You will be redirected to the Add Account menu.{end}")
        add_account()
        set_account()
    elif command.startswith("/switch") or command.split(" ")[0] == "/s":
        serialized_users = [user.lower() for user in usernames]

        if account_set_by_argument and config["verify_method"] == "all":
            wait(4, f"{nl}You have selected your account using -a, which only verifies that account's cookie.\n{underline}Therefore, you cannot use the /switch command.{end}\nChange the cookie verification mode in /settings to bypass this.")
            return
        elif len(config["cookies"]) == 1:
            wait(1.5, f"{nl}{underline}You don't have any other accounts to switch to.{end}")
            return

        if arg == "":
            wait(1, f"{nl}{underline}You will be redirected to the Account Selection menu.{end}")
            set_account()
        elif arg.isdecimal():
            cid = int(arg) - 1
            if cid == id:
                wait(1, f"{nl}{underline}You are already using the @{usernames[id]} account.{end}")
                return

            if (cid + 1) > len(config["cookies"]) or cid == -1:
                wait(0.75, f"{nl}{underline}This Account ID is invalid.{end}")
                return

            set_account(cid)
        elif arg in serialized_users:
            if arg == usernames[id].lower():
                wait(1, f"{nl}{underline}You are already using the @{usernames[id]} account.{end}")
                return

            set_account(serialized_users.index(arg))
        else:
            wait(1, f"{nl}{underline}Invalid argument. See /docs for proper documentation.{end}")
            return
    elif command in ["/df", "/declinefirst"]:
        monitoring = False
        decline_first_server = False if decline_first_server else True
    elif command in ["/m", "/monitoring"]:
        decline_first_server = False
        monitoring = False if monitoring else True
    elif command == "/alias":
        clear()
        snipe_alias = f"alias snipe='python3 {__file__}'"

        print(f"{gold}[Add ZSH Alias]{end}")
        print(f"The alias <snipe> will be created, which will point to RoSniper.")
        print(f"See /docs for more information on the alias.")
        print(f"To remove the <snipe> alias, delete the entry from ~/Documents/.profile.")

        print(f"\n{bold}Full Alias Code: '{snipe_alias}'{end}")
        input(f"Press ENTER to confirm adding the alias <{underline}snipe{end}> to your ZSH aliases. ")
        os.system(f"echo \"{snipe_alias}\" >> ~/Documents/.profile")
        wait(1, f"\n{underline}Successfully added the <snipe> alias.{end}")
        return
    elif command in ["/settings"]:
        change_settings()
    else:
        similar_commands = []
        list_of_commands = ["/add", "/addaccount", "/alias", "/changelog", "/del", "/df", "/declinefirst", "/docs", "/help", "/m", "/monitoring", "/logout", "/s", "/switch"]
        for cmd in list_of_commands:
            if command in cmd or cmd in command:
                similar_commands += [cmd]
        if len(similar_commands) == 0 or similar_commands == list_of_commands:
            wait(2, f"{nl}{underline}Invalid command: \"{command}\"{end}\nType /docs to see documentation on commands.")
        elif command in list_of_commands:
            wait(2, f"{nl}{underline}This command exists, but it requires arguments.{end}\nType /docs to see documentation on the arguments for commands.")
        else:
            wait(2 + (0.25 * len(similar_commands)), f"{nl}{underline}Invalid command: \"{command}\". Perhaps you meant \"{"\", \"".join(similar_commands)}\"?{end}\nType /docs to see documentation on commands.")

def client():
    global users
    global online_data
    global current_user
    global declined_servers
    global prepare_roblox
    global current_server
    global checks_since_start

    global monitoring
    global decline_first_server

    clear()
    if config["show_sniping_information"]:
        print(f"{gold}[Times Checked: {checks_since_start}] [Account: @{usernames[id]}]{end}")
        if monitoring:
            print(f"{bold}You're currently in Monitoring Only Mode. Join-sniping is disabled.{end}")
            print("Press CTRL+C at any time to copy information.\n")
        elif decline_first_server:
            print(f"{bold}You're currently using Decline First Server.{end}")
            print(f"The first server the priority user (@{users[current_user]}) joins will be declined.\n")
    else:
        print(f"{gold}[Some information has been hidden.]{end}")

    for i, user in enumerate(users):
        status = online_data["userPresences"][i]["userPresenceType"]
        place_id = online_data["userPresences"][i]["placeId"]
        server_id = online_data["userPresences"][i]["gameId"]
        user_label = f"{bold + "[Priority] " + end if i == current_user and not monitoring else ""}{user}"

        if status == 1:
            if i == current_user and prepare_roblox and not monitoring:
                # open_link("roblox://") # TODO: check if this works on ios (it doesn't; this will be phased out properly later)
                current_server = ""
                prepare_roblox = False
            print(f"{user_label} is on the Roblox website!")
        elif status == 2 and place_id == server_id == None:
            print(f"{user_label} has their joins off, or you aren't following them.")
            print(f"   -> Follow them @ https://roblox.com/users/{data["userIDs"][i]}/profile")
            print("   -> This screen will automatically update when you follow/friend the user.")
        elif status == 2 and current_server != server_id:
            if decline_first_server and i == current_user:
                declined_servers += [server_id]
                decline_first_server = False

            if server_id in declined_servers:
                print(f"{user_label} is in a server you declined (roblox://experiences/start?placeId={place_id}&gameInstanceId={server_id}).")
                continue
            elif current_user != i and not monitoring:
                if input(f"\n{user} is in a game, but you are focusing on {users[current_user]}.\nPress ENTER to focus on {user}, or type 'q' to decline. ").lower().strip().startswith("q"):
                    print(f"Declined to join {user}. RoSniper will still check for {user}, but won't show you that server.")
                    declined_servers += [server_id]

                    if input(f"   -> Would you like to focus on {user}, so you can join them next time (y/n)? ").lower().strip().startswith("y"):
                        current_user = i

            if not server_id in declined_servers:
                if not monitoring:
                    open_link(f'roblox://experiences/start?placeId={place_id}&gameInstanceId={server_id}')
                print(f"{user_label} is in a game: {underline}roblox://experiences/start?placeId={place_id}&gameInstanceId={server_id}{end}")
                current_user = i
                prepare_roblox = True
                current_server = server_id
        elif status in [0, 3]:
            if not prepare_roblox and current_user == i:
                prepare_roblox = True
            print(f"{user_label} is {"offline" if status == 0 else "in Roblox Studio"}.")
        elif current_server == server_id:
            print(f"{user_label} is in a game: {underline}roblox://experiences/start?placeId={place_id}&gameInstanceId={server_id}{end}")

def client_exception(error):
    global checks_since_start

    clear()
    print(f"{gold}[Times Checked: {checks_since_start}]{end}")
    print(error)

# if arguments are passed, close RoSniper on restart
clear()
if "!close_after_restart" in sys.argv:
    exit()

# save/load config file and verify it
if os.path.exists(config_path):
    try:
        config = json.loads(open(config_path).read())
    except Exception as e:
        os.remove(config_path)
        input(f"An error occured while loading config.json: {e} ")
        os.execl(sys.executable, sys.executable, *sys.argv)
else:
    config = {}

for key in default_config.keys():
    if not key in config.keys():
        config[key] = default_config[key]
    elif not isinstance(config[key], type(default_config[key])):
        config[key] = default_config[key]
    
    if isinstance(config[key], (int, float)):
        if config[key] < 0:
            config[key] = default_config[key]
    elif isinstance(config[key], list) and key == "recent_users":
        config[key] = [item for item in config[key] if isinstance(item, str)]
    elif isinstance(config[key], list) and key == "cookies":
        config[key] = [item for item in config[key] if isinstance(item, object)]
        required = {"cookie", "username", "display_name"}

        marked_for_deletion = []
        for cookie in config[key]:
            if not required.issubset(cookie):
                marked_for_deletion.append(cookie)
        for cookie in marked_for_deletion:
            del config[key][config[key].index(cookie)]
fix_recents()
save()

usernames = []
display_names = []
valid_accounts = []
monitoring = False
decline_first_server = False
account_set_by_argument = False

# save or add a .ROBLOSECURITY cookie
if len(config["cookies"]) == 0:
    add_account()

# process args
session = requests.Session()
if len(sys.argv) > 1:
    for arg in sys.argv[1:]:
        if arg == "-m":
            monitoring = True
            decline_first_server = False
        elif arg == "-d":
            decline_first_server = True
            monitoring = False
        elif arg.startswith("-a") and arg.replace("-a", "").isdecimal():
            id = int(arg[2:]) - 1
            if len(config["cookies"]) < (id + 1):
                wait(1, f"{underline}Invalid Account ID. The highest usable Account ID is {len(config["cookies"])}.{end}")
                exit()

            account_set_by_argument = True
            set_account(id)
        elif "-a" in arg and not arg.replace("-a", "").isdecimal():
            wait(1, f"{underline}Please enter a numeric Account ID.{end}")
            exit()
        else:
            continue
    sys.argv = [arg for arg in sys.argv if not arg in ("-m", "-d") and not arg.startswith("-a")]

# verify cookies depending on the method chosen
for i, cookie in enumerate(config["cookies"][:]):
    if account_set_by_argument and i == id:
        if not check_cookie(config["cookies"][i]):
            wait(1, f"{underline}The selected account has an invalid cookie.{end}")
            exit()
    if config["verify_method"] == "all" and not account_set_by_argument:
        if check_cookie(cookie):
            display_names += [cookie["display_name"]]
            usernames += [cookie["username"]]
        else:
            replace_cookie(i)
    else:
        display_names += [cookie["display_name"]]
        usernames += [cookie["username"]]
if not account_set_by_argument:
    set_account()
session.close()

if len(config["cookies"]) > 0:
    header = {
        "Cookie": f".ROBLOSECURITY={config["cookies"][id]["cookie"]}"
    }
else:
    add_account()

while True:
    clear()
    if "!close_after_restart" in sys.argv:
        break

    if len(sys.argv) == 1:
        print(f"{gold}{bold}[RoSniper]{end}")
        print(f"Version {version} ({"binary" if getattr(sys, 'frozen', False) else "source"})")
        print("Join-snipes accounts that the logged-in user can join!")
        print(f"Cookie verification method: {config["verify_method"].replace("prog", "progressive")}")

        if config["show_tips"] == True:
            print(f"{gold}\n[Tips]{end}")
            print("  - Type /changelog to view RoSniper's latest updates.")
            print("  - Type /help or /docs if you're confused by a command/setting.")
            print("  - Type /settings to change any of RoSniper's settings!")

        if config["show_recent_users"]:
            print(f"\n{gold}[Recent Users]{end}")
            for user in range(len(config["recent_users"])):
                print(f"[{user + 1}] {bold}{config["recent_users"][user]}{end}")
            
            if len(config["recent_users"]) == 0 and config["show_tips"]:
                print("No saved users! Join-snipe some users to save them to this list!")
                print(f"You can save up to {config["recent_users_length"]} users in this list{" by default. Run /set [MAX_LENGTH] to change this." if config["recent_users_length"] == 5 else "."}")
            elif len(config["recent_users"]) == 0:
                print("No saved users!")

        print("")
        if decline_first_server:
            print(f"{underline}Decline First Server is Active!{end}")
        if monitoring:
            print(f"{underline}Monitoring Only Mode is Active!{end}")
        
        if usernames[id].lower() == config["easter_egg_user"].lower() and config["easter_egg_enabled"]:
            print(f"\033[38;5;227mLogged in as @{usernames[id]},\033[0m \033[38;5;26mwho is N00B\033[0m \033[38;5;70m(he da best noob)\033[0m")
        else:
            print(f"Logged in as {bold}{display_names[id]} (@{usernames[id]}){end}")

    try:
        if len(sys.argv) == 1:
            user = input(f"Enter a username, recent user ID, or command{", hax0r" if usernames[id].lower() == config["easter_egg_user"].lower() else ""}: ").lower().strip()
            nl = "\n"
        else:
            user = " ".join(sys.argv[1:]).lower()
            sys.argv.append("!close_after_restart")
            nl = ""

        if user == "":
            wait(0.75, f"{underline}{nl}A user or command is required.{end}")
            if len(sys.argv) == 1:
                continue
            else:
                sys.argv.remove(-1)
    except KeyboardInterrupt:
        exit()

    # run commands
    try:
        terminal_size = os.get_terminal_size()
        if user.startswith("/"):
            run_command(user)
            continue
    except KeyboardInterrupt:
        exit()

    # check if the user enters a recent User ID
    users = user.replace(" ", "").split(",")
    if "" in users:
        users.remove("")
    for i, user in enumerate(users):
        if len(user) < 3 and user.isdecimal():
            if int(user) <= len(config["recent_users"]):
                users[i] = config["recent_users"][int(user) - 1].lower()
            else:
                del users
                wait(0.75, f"{underline}{nl}Recent user not avaliable.{end}")
                break

        if users[i] == usernames[id].lower() and not monitoring:
            wait(1.5, f"{underline}{nl}You can't RoSnipe yourself unless you're using the Monitoring mode.{end}")
            delete_recent_user(users[i])
            del users
            break

    if not "users" in globals():
        continue

    # validate usernames
    try:
        data = {
            "usernames": users
        }
        req = json.loads(requests.post("https://users.roblox.com/v1/usernames/users", json=data).text)
        ids = [user["id"] for user in req["data"]]
        unames = [user["name"].lower() for user in req["data"]]

        if len(unames) != len(set(unames)):
            wait(1, f"{underline}{nl}You can't snipe the same user twice.{end}")
            continue

        faulty_users = [user for user in users if user not in unames]
        if len(faulty_users) > 0:
            [delete_recent_user(user) for user in faulty_users]
            wait(1.5, f"{underline}{nl}We searched far and wide, but these users don't exist: [@{", @".join(faulty_users)}]{end}")
            continue

        user_id_map = dict(zip(unames, ids))
        data = {
            "userIDs": [user_id_map[user] for user in users]
        }
    except Exception as e:
        err = f"{type(e).__module__}.{type(e).__name__}"
        if err in errors.keys():
            wait(1.5, f"{underline}{errors[err]}{end}")
            exit()
        else:
            wait(1.5, f"{underline}An error has occured: {err}{end}")

    # save usernames to Recent Users
    if len(sys.argv) == 1:
        for user in users:
            delete_recent_user(user)
            config["recent_users"].insert(0, user.lower())
        fix_recents()

    # start the RoSniper client
    clear()
    current_user = 0
    current_server = ""
    declined_servers = []
    prepare_roblox = True
    checks_since_start = 0

    session = requests.Session()
    session.headers.update(header)

    sigkill = 0
    watchdog_thread = threading.Thread(target=stop_thread)
    watchdog_thread.start()

    while True:
        try:
            checks_since_start += 1
            req = session.post(url="https://presence.roblox.com/v1/presence/users", json=data, timeout=5)
            if req.ok:
                online_data = json.loads(req.text)
                client()
                time.sleep(config["delay"])
            else:
                client_exception(f"<{req.status_code}> {errors["requests.exceptions.ConnectionError"]}")
                time.sleep(config["delay"])

            if sigkill:
                raise KeyboardInterrupt
        except requests.exceptions.ConnectionError:
            client_exception(f"{errors["requests.exceptions.ConnectionError"]} Retrying in 1s...")
            wait(1)
        except KeyboardInterrupt:
            if monitoring and input("ENTER detected. Type \"c\" + ENTER to continue or press ENTER again when you are done copying information. ") == "c":
                sigkill = 0
                watchdog_thread = threading.Thread(target=stop_thread)
                watchdog_thread.start()
                continue
            break
        except Exception as e:
            err = f"{type(e).__module__}.{type(e).__name__}"
            client_exception(errors[err] if err in errors.keys() else f"An error has occured: {err}")
            import traceback
            traceback.print_exc()
            input("Press ENTER to return to the main menu. ")
            break
    session.close()
    monitoring = False
    decline_first_server = False