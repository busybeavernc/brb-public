<p align="center"><img src="assets/logo.png" alt="BRB - Be Right Back" width="420"></p>

**BRB** records a short, seamless loop of you, then lets you switch between that loop and your live webcam in a video meeting, so you can step away for a moment (a restroom break, a coffee refill) without your camera going dark and distracting everyone. Works with Google Meet, Microsoft Teams, Webex, Zoom and other meeting apps that let you choose a camera. Windows 10/11 and macOS 13+.

It's meant for short, courteous breaks, not for faking attendance or getting around attendance checks, identity checks, exams or any meeting where your live presence is required; see the [EULA](https://brb.happyhacks.io/eula).


**Download: [brb.happyhacks.io](https://brb.happyhacks.io/)** (picks the right file for your Windows PC or Mac), or grab a file from the [latest release](https://github.com/busybeavernc/brb-public/releases/latest).


## Install

1. Download **BRBSetup.exe** from the [latest release](https://github.com/busybeavernc/brb-public/releases/latest) and run it. No admin rights needed. It adds a Start-menu entry, an optional desktop shortcut, and an uninstall entry in *Settings → Apps*.
2. BRB opens with a short **setup guide**:
    1. **Add the HappyHacks Virtual Camera** (the installer does this; Windows asks for permission once).
    2. **Choose your webcam.**
    3. **Record your first loop.**
    4. **Pick "HappyHacks Virtual Camera" as your camera** in your meeting app.

You can reopen the guide any time from the *Setup guide* button. OBS Studio is not needed.

Your loops and settings live in `%APPDATA%\BRB` and are kept if you uninstall. A copy run from its own folder that already contains `config.json` or `loops\` (as earlier versions did) keeps using that folder.

### Mac
1. Download the Mac disk image from the [latest release](https://github.com/busybeavernc/brb-public/releases/latest): **BRB-mac-arm64.dmg** for Apple Silicon (M1 or newer) or **BRB-mac-x86_64.dmg** for Intel Macs. Open it and drag **BRB** onto **Applications**.
2. The first time, macOS says BRB *"can't be opened because Apple cannot check it for malicious software"*, because the app isn't notarized by Apple yet. Click **OK**, go to *System Settings → Privacy & Security*, scroll down and click **Open Anyway**, then open it again and choose **Open**. On macOS 14 or older, **right-click → Open** also works. A Terminal fallback: `xattr -dr com.apple.quarantine /Applications/BRB.app`.
3. Allow the **camera** when macOS asks.
4. **OBS Studio is needed on a Mac.** BRB sends your picture through the free OBS Virtual Camera, because a Mac camera driver of our own needs a paid Apple developer certificate. The setup guide checks whether OBS and its camera are installed. If they aren't, it has a **Download OBS Studio** button ([obsproject.com/download](https://obsproject.com/download)) and walks you through the one-time steps:
    1. Install OBS Studio 30 or newer.
    2. Open OBS, click **Start Virtual Camera**, and allow the camera extension in *System Settings → General → Login Items & Extensions → Camera Extensions*.
    3. Click **Stop Virtual Camera** and quit OBS. You don't need to open it again.
5. In your meeting app's video settings, choose **OBS Virtual Camera**. Keep OBS's own virtual camera stopped while BRB is running.
6. **Allow BRB on your Mac.** The setup guide has a page for this. It shows a ✓ for each permission once it's on, and its buttons open the right Settings page:
    - **Camera** (*Privacy & Security → Camera*): turn on BRB. macOS usually asks the first time it starts.
    - **Input Monitoring** (*Privacy & Security → Input Monitoring*): this lets the hotkeys work while your meeting app is in front. Turn on BRB; if it isn't listed, click **+** and pick it from Applications. When macOS offers **Quit & Reopen**, accept, or use the guide's **Reopen BRB** button. On most Mac keyboards the hotkeys are **fn+F9** and **fn+F10**.
    - **OBS camera extension** (*General → Login Items & Extensions → Camera Extensions*): from step 4.

   BRB isn't signed by Apple yet, so macOS can treat an update as a new app and ask again. If the hotkeys stop working after an update, switch Input Monitoring off and on for BRB.

On a Mac, the microphone is silenced by setting the input volume to 0 while the LOOP is on air, then setting it back. Loops and settings live in `~/Library/Application Support/BRB`. Updates install themselves the same way as on Windows, as long as BRB runs from *Applications* and not from the disk image. Hiding from screen sharing uses macOS's "don't share this window" setting; some recent screen-capture methods may still show the window.

### Text size
On a Mac, text follows the system's standard size. *Settings → Text size* (or **Ctrl/Cmd +** and **Ctrl/Cmd −**, with **Ctrl/Cmd 0** to reset) makes it smaller or larger in every window, from 85% to 175%.

### Starting up
Loading the AI model and opening the webcam takes a few seconds, so a splash screen with the logo shows what's happening until the window opens.

### Updates
A little while after it opens, BRB checks for a newer version in the background and downloads it, without slowing anything down. The update installs the next time you open BRB (a small progress window shows for a few seconds, then BRB opens), or straight away with *Settings → Updates → Restart to update*. *Settings → Updates → Check now* checks manually. An update never interrupts you while the LOOP is on air or a recording is running.

### Code signing (self-signed)
Release files are signed with a self-signed certificate (`doppleganger-publisher.cer` is attached to each release). Windows only trusts it on PCs that choose to: tick *Trust the BRB publisher on this PC* in the installer, and Windows asks you to confirm. Other PCs still see the SmartScreen "unknown publisher" prompt (**More info → Run anyway**). A commercial code-signing certificate would remove that prompt everywhere; the build already supports one, so just swap the secrets.

## The window

| Area | What it does |
|---|---|
| **Toolbar** | *Settings*, *Setup Guide*, and *View*: Normal or Mini Bar, larger / smaller text. |
| **LIVE / LOOP** | What your meeting sees right now. LIVE is green, LOOP is apricot. The preview shows it too: a pulsing **ON AIR** sign and a border in the same colour. While recording, the badge turns red with the time (● REC 0:42 / 1:30). |
| **Sync** | How seamless a cut would be right now (green = in sync). |
| **Cut button** | **Tap:** cut immediately (hard cut). **Hold:** BRB waits and cuts by itself the moment you're in sync; let go first to cancel. The button wears the colour of where you're cutting *to*. |
| **Mini Bar (F10) / Record loop (R)** | Switch to the Mini Bar; record a new loop (see below). |
| **Webcam** | Pick which camera is your live feed (virtual cameras are never offered). |
| **Loops** | Your loop library: thumbnails, names (*Rename*), *Use*, *Delete*. BRB adjusts the loop's brightness and colour to your room's light right now (*Settings → Match the loop to the room's lighting*, on by default; your live picture is never changed), so a cut doesn't jump if the light has changed since you recorded. A ⚠ appears when the difference is too big for that (a much darker or brighter room, very different light). |
| **Mini Bar** (*View → Mini Bar*) | A compact always-on-top window to park beside your meeting: just the preview, as large as it fits, with the ON AIR sign, a small **Cut** button and **Full view** under it, and the sync meter along the bottom. Outlines are drawn bolder here. Drag it by the BRB mark (or the picture); *Full view*, **F10** or **M** brings the window back. |
| **Settings** | License, text size, privacy, crossfade, guides, outlines, overlay strength, **recording length (60-600 s, default 90)**, the camera, updates. |

**Optional BRB watermark:** the *BRB Watermark* switch (in the main window, or *Settings → Watermark*) adds a "BRB · Be right back" watermark to what your meeting sees, only while the LOOP is on air. It's off by default; turn it on if your organizer asks for it, or if you prefer people to know you've stepped away. While you're LIVE the preview shows it faintly: drag it to move it and scroll over it to resize it (*Settings → Watermark* also has a size slider and a reset). Keep it on you, low on your chest say: meeting apps' background blur and virtual backgrounds replace everything that isn't you, including a watermark in a corner.

**Hidden from screen sharing:** BRB's windows (main, mini bar, setup, settings) are excluded from screen capture. When you share your screen, viewers see what's behind them. This also hides them from your own screenshots. Turn it off in *Settings → Privacy*.

**Silence while on the LOOP:** loops never contain sound, since BRB only handles video. While the LOOP is on air, BRB also **mutes your microphone** at the Windows level, so nothing you say or no background noise goes out, and unmutes it the moment you cut back to live. It only touches microphones that were unmuted, and if the app is ever closed unexpectedly while muted, your mic is restored the next time it starts. Turn it off in *Settings → Privacy*.

## Hotkeys (work while your meeting app is in front)

| Key | Action |
|---|---|
| **F9** | **Tap** = cut now. **Hold** = cut when in sync |
| **F10** | Switch between the full window and the Mini Bar |
| **P** | Rehearse cut (in BRB's window) |
| Space | Same as F9 (tap/hold), while the BRB window is focused |
| R | Record a loop; press again (or Esc) to **cancel** a recording in progress. Nothing is saved |
| M | Same as F10, while a BRB window is focused |
| K / C | Next webcam / calibrate the room (optional) |
| E | End the recording now (final stretch) |
| O | Show or hide the live (green) and loop (apricot) **outlines** |
| G / M | Show or hide guides / switch to the mini bar |

The tray icon (by the clock) has the same commands, plus a webcam picker and Install/Remove camera.

## Finding you in the picture (no setup)

BRB uses **AI person detection** (Google's MediaPipe selfie segmentation, the kind of model video-call apps use for background blur) to find you in every frame. It needs no setup, works in any room and with any webcam, and copes with lighting changes. The mask is snapped to real edges in the picture (guided filter, plus GrabCut for the start-pose silhouette), so hair and shoulders get a clean outline.

*Settings → Calibrate room* is still there as an optional fallback, and is used automatically only if the AI model can't run on a PC. Lean or step slowly to the side the banner asks for while it learns what the empty room looks like.

## Free time and license keys
- **Free:** every computer gets **30 minutes of LOOP time** in total. The clock runs only while the LOOP is on air; the live camera, recording loops and everything else are never limited.
- **Running out:** when 5 minutes are left, BRB tells you (out loud and in a note on top of your meeting) and switches from the Mini Bar to the full window. When the free time runs out while your LOOP is on air, you aren't cut off mid-meeting: the preview gets a pulsing red outline, and you have time to get a license key or cut back to LIVE yourself. In the last minute BRB turns on the face guide and cuts back to LIVE the moment you're in sync, so nobody sees a jump.
- **No connection:** the LOOP needs the internet to go on air. If the connection drops while it's on air, it stays on until you cut back to LIVE.
- **Unlimited:** a license key from [brb.happyhacks.io/license](https://brb.happyhacks.io/license): **$6.99/month billed yearly** ($83.88) or **$9.99 month to month**. Both renew automatically; cancel any time on your account page to stop the next renewal. All payments are final: no refunds or partial refunds. **Holiday special:** order the annual plan by December 31 and your first year is **$4.99/month** ($59.88).
- **Applying a key:** click **Get License Key** (or *Settings → License key…*), paste the key, click **Apply**. A key works on one computer; to move it to a new one, contact support.
- **Internet:** BRB checks your free time or license with brb.happyhacks.io, so the LOOP needs an internet connection.

## Recording a loop

When you press **Record** (button, **R** or the tray menu), a short *Before you record* card lists what to expect first:
- Sit the way you will in the meeting.
- Hold still for the first 10 seconds.
- Keep movement subtle and natural: blink, breathe, nod slightly, glance at your screen.
- Avoid anything memorable, like big laughs, waves, touching your face or drinking. The loop repeats, so a distinctive moment gets noticed the second time.
- Come back to the start pose for the last 10 seconds.
- Keep the room the same.

Press **Continue** (or **R** again). BRB then waits while you get comfortable: when you're ready, press **Enter** or **Space** (or the **Start recording** button) and the countdown begins. You can turn the card off with *Don't show this again* or in Settings.

**Spoken guidance:** a voice talks you through the recording: getting ready, the countdown, when to hold still, when to relax, halfway, when to return to your starting position, and when you're done. Turn it on or off, and pick the voice, in *Settings → Voice* (or with the switch on the tips card). *Settings → Voice* can also play a soft chime when you cut to LOOP or back to LIVE; use headphones for that, as a meeting microphone may pick it up from speakers. While a new loop is being stitched, a small progress window appears and cuts are paused for a moment.

| Time (default 90 s; *Settings → Recording*: 60-600 s) | What you'll see | What to do |
|---|---|---|
| Getting ready | "Get comfortable – press Enter or Space when you're ready" | Take your time; press Enter or Space |
| 3 s countdown | "Get in your start pose" | Settle into a comfortable, centered position |
| 0–10 s | **HOLD STILL** + movement meter | No big head or body movement; this becomes the loop's first frame and your silhouette |
| 10–80 s | "Recording – move naturally" | Look at the screen, nod, blink, look like you're listening |
| 80–90 s | "Step back into your silhouette" + first-frame thumbnail + **Match %** | Line up with the silhouette and copy your starting expression; it **glows green** when you're back. Hold still |

The app finds the frame in the final seconds that best matches the first, ends the loop there, and adds a few motion-matched bridge frames if needed, so the restart is invisible. The loop starts at its first frame the first time you cut to it, then keeps playing in the background, so later cuts pick it up wherever it is.

## Name alerts (Beta, Windows, optional)

*Beta: may miss names or react to similar-sounding words, especially with background noise or several people talking. Use* Send feedback *next to the switch to tell us how it works for you.*

Stepping away while your loop runs? Turn on **Settings → Name alerts** (or the *Name alerts* step of the setup guide), and enter the names people use for you, separated by commas: for example *Jim, Jimmy, Jim Smith*. If a name is unusual, type it the way it sounds.

While the LOOP is on air, BRB listens to your meeting for those names. When someone says one, a window pops up on top of everything with what they said (for example *"Jim, can you walk us through the numbers?"*, marked **Question for you** when it sounds like one), your taskbar button flashes, and an alert sound repeats until you're back. Press **F9** or **Go LIVE** to return, or **Dismiss**. The window never appears in screen shares.

- **Sensitivity:** *Normal* alerts only when the speech model confirms it heard your name, so "gym" doesn't set off "Jim". *High* alerts on every possible match; *Low* needs a clearer match.
- **Test: say your name** listens to your microphone for 6 seconds and shows what it heard.
- **Private by design:** it only listens while the loop is on air, holds at most the last 10 seconds of meeting audio in memory (never saved or sent), and only turns the moment around your name into text. Everything runs on your computer.
- Your own voice isn't part of it: BRB listens to what your PC plays, which is the other participants.

## Before you cut

- **Before the first cut**, the loop's start pose shows as a soft apricot shape with your green outline on top (with outlines on). Line them up ("In start pose – cut is seamless"), then cut, or just *hold* F9 and let BRB cut when you're there. The white silhouette appears only while recording.
- **After that**, the preview shows the off-air feed faded over the on-air one: the loop while you're LIVE, your camera while the LOOP is on air. Line up until the green border appears, or hold F9.
- **Outlines** (O, or the switch under the sync meter): a green line traces you live and an apricot line traces the loop. When the two lines sit on top of each other, the cut is seamless.
- **Preview views**: the switch at the top (or *View → Preview*) picks **Overlay** (the loop faded over your camera, the default and best for lining up), **Side by side** (LOOP left, LIVE right) or **Stacked** (LOOP above, LIVE below). **ON AIR** marks whichever the meeting sees, and the Mini Bar follows your choice.
- **Auto-crop**: one click crops the preview to you with a little room around (click again for the whole picture; *View → Crop* has fixed sizes). It's the preview only: the meeting always gets your whole picture.
- **Controls panel**: the panel icon at the top right (or **Ctrl+\\**) hides the panel to give the picture the whole window; the cut button and main shortcuts then sit on the picture.
- **Face guide** (Beta: works best facing the camera in even light): the loop's eyes, nose and mouth and yours, with a hint to line them up - while you're LIVE and while the LOOP is on air (to come back seamlessly). Not shown in the Mini Bar, where it's too small to read.
- **Green glow**: when a cut would be seamless, a green glow appears around you - the same signal as at the end of recording a loop - in the full window and the Mini Bar.
- **Rehearse cut** (**P**, or the button under the cut button): plays the cut in the preview exactly as the meeting would see it - lighting match, watermark and all - then goes back to normal. Nothing changes on air.
- **Blur background** switch (on by default): softens the room behind you in the preview so you stand out and it's less distracting. Turn it off to see the room sharp. It only changes your preview; the meeting still sees your camera (or loop) as usual.

## The HappyHacks Virtual Camera

A small DirectShow camera filter (64- and 32-bit) installed in `C:\ProgramData\BRB`, built from [softcam](https://github.com/tshino/softcam) (MIT) with its own name and ID, so it never clashes with OBS or other virtual cameras.

Meeting apps and browsers list it as **HappyHacks Virtual Camera**. The installer adds it, and BRB installs or updates it by itself when needed (Windows asks for permission). On Windows BRB always uses it, never OBS, unless you set `output_camera` to `obs`. Your meeting app can select it any time. Whenever the BRB app isn't running (not started yet, or quit), the camera shows a neutral dark **"Camera starting…"** picture. It's deliberately generic, because meeting participants can see it, and it's never a frozen frame of you. To make sure the camera always has a real picture, turn on *Settings → Start BRB when Windows starts*; it opens minimized.

## Settings file

`config.json` in the data folder. Useful fields: `camera_name`, `output_camera` (`auto`/`brb`/`obs`), `width`/`height`/`fps`, `loop_seconds`, `hold_still_seconds`, `return_prompt_seconds`, `crossfade_ms`, `overlay_opacity`, `hotkey`, `view_hotkey` (pynput format, e.g. `"<ctrl>+<alt>+l"`), `mute_mic_on_loop`, `loop_badge`, `hide_from_screen_share`, `auto_update`.
