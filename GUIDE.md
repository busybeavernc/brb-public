<p align="center"><img src="assets/logo.png" alt="BRB - Be Right Back" width="420"></p>

**BRB** records a short, seamless loop of you, then lets you switch between that loop and your live webcam in a video meeting, so you can step away for a moment (a restroom break, a coffee refill) without your camera going dark and distracting everyone. Works with Google Meet, Microsoft Teams, Webex, Zoom and other meeting apps that let you choose a camera. Windows 10/11 and macOS 13+.

It's meant for short, courteous breaks, not for faking attendance or getting around attendance checks, identity checks, exams or any meeting where your live presence is required; see the [EULA](https://brb.happyhacks.io/eula).

## Install {#install}

**Download: [brb.happyhacks.io](https://brb.happyhacks.io/)** picks the right file for your Windows PC or Mac. No account is needed. You can also grab a file from the [latest release](https://github.com/busybeavernc/brb-public/releases/latest).

### Windows {#install-windows}

1. Download **BRBSetup.exe** and run it. No admin rights needed. It adds a Start-menu entry, an optional desktop shortcut, and an uninstall entry in *Settings → Apps*.
2. If Windows shows *"Windows protected your PC"*, click **More info → Run anyway** (see [Code signing](#code-signing)).
3. The installer adds the **HappyHacks Virtual Camera**; Windows asks for permission once. OBS Studio is not needed.
4. BRB opens with the **Setup Guide**: carry on with the [Quick start](#quick-start).

Your loops, images and settings live in `%APPDATA%\BRB` and are kept if you uninstall.

### Mac {#install-mac}

1. Download the Mac disk image: **BRB-mac-arm64.dmg** for Apple Silicon (M1 or newer) or **BRB-mac-x86_64.dmg** for Intel Macs. Open it and drag **BRB** onto **Applications**.
2. The first time, macOS says BRB *"can't be opened because Apple cannot check it for malicious software"*, because the app isn't notarized by Apple yet. Click **OK**, go to *System Settings → Privacy & Security*, scroll down and click **Open Anyway**, then open it again and choose **Open**. On macOS 14 or older, **right-click → Open** also works. A Terminal fallback: `xattr -dr com.apple.quarantine /Applications/BRB.app`.
3. Allow the **camera** when macOS asks.
4. **OBS Studio is needed on a Mac.** BRB sends your picture through the free OBS Virtual Camera, because a Mac camera driver of our own needs a paid Apple developer certificate. The Setup Guide checks whether OBS and its camera are installed. If they aren't, it has a **Download OBS Studio** button ([obsproject.com/download](https://obsproject.com/download)) and walks you through the one-time steps:
    1. Install OBS Studio 30 or newer.
    2. Open OBS, click **Start Virtual Camera**, and allow the camera extension in *System Settings → General → Login Items & Extensions → Camera Extensions*.
    3. Click **Stop Virtual Camera** and quit OBS. You don't need to open it again.
5. **Allow BRB on your Mac.** The Setup Guide has a page for this. It shows a ✓ for each permission once it's on, and its buttons open the right Settings page:
    - **Camera** (*Privacy & Security → Camera*): turn on BRB.
    - **Input Monitoring** (*Privacy & Security → Input Monitoring*): lets the hotkeys work while your meeting app is in front. Turn on BRB; if it isn't listed, click **+** and pick it from Applications. When macOS offers **Quit & Reopen**, accept, or use the guide's **Reopen BRB** button. On most Mac keyboards the hotkeys are **fn+F9** and **fn+F10**.
    - **OBS camera extension** (*General → Login Items & Extensions → Camera Extensions*): from step 4.
6. In your meeting app, choose **OBS Virtual Camera**. Keep OBS's own virtual camera stopped while BRB is running.

!!! note "Hotkeys stopped after an update?"
    BRB isn't signed by Apple yet, so macOS can treat an update as a new app and ask again. Switch Input Monitoring off and on for BRB.

On a Mac, the microphone is silenced by setting the input volume to 0 while the LOOP is on air, then setting it back. Loops and settings live in `~/Library/Application Support/BRB`. Hiding from screen sharing uses macOS's "don't share this window" setting; some recent screen-capture methods may still show the window.

### Updates {#updates}

A little while after it opens, BRB checks for a newer version in the background and downloads it, without slowing anything down. The update installs the next time you open BRB (a small progress window shows for a few seconds), or straight away with *Settings → Updates → Restart to update*. An update never interrupts you while the LOOP is on air or a recording is running. On a Mac, updates install themselves as long as BRB runs from *Applications* and not from the disk image.

### Code signing (Windows) {#code-signing}

Release files are signed with a self-signed certificate (`doppleganger-publisher.cer` is attached to each release). Windows only trusts it on PCs that choose to: tick *Trust the BRB publisher on this PC* in the installer, and Windows asks you to confirm. Other PCs still see the SmartScreen "unknown publisher" prompt (**More info → Run anyway**).

## Quick start {#quick-start}

About five minutes from install to your first break.

### 1. Follow the Setup Guide {#qs-setup-guide}

![The Setup Guide on first start](/static/guide/setup-guide.jpg)

BRB opens with a short Setup Guide: check the virtual camera, choose your webcam and record your first loop. Reopen it any time with **Setup Guide** in the toolbar. Loading the AI model and opening the webcam takes a few seconds the first time, so a splash screen shows what's happening.

### 2. Choose your webcam {#qs-webcam}

Pick your real camera under **Webcam** in the right panel. Virtual cameras (BRB's own, OBS's) are never offered, so BRB can't end up filming itself. If no webcam is found, BRB says so and keeps working; plug one in and pick it from the list.

### 3. Record your first loop {#qs-record}

Press **Record loop (R)**. BRB [checks your camera and room](#room-check), lets you [pick the loop length](#loop-length), then a voice talks you through a 90-second recording: hold still, move naturally, come back to where you started. See [Recording a loop](#recording).

!!! tip "Tip"
    Record just before a meeting, or even during one once the hellos are done. See [When to record](#when-to-record).

### 4. Pick the virtual camera in your meeting app {#qs-meeting-camera}

In Zoom, Teams, Meet or Webex, open the video settings and choose **HappyHacks Virtual Camera** (on a Mac, **OBS Virtual Camera**). Your meeting now sees whatever BRB has **ON AIR**: your live camera by default.

### 5. Step away and come back {#qs-cut}

- **Leaving:** press **F9** (or the **Cut to LOOP** button). The meeting sees your loop and your microphone is muted.
- **Coming back:** sit where you were, then **hold F9**. BRB cuts back to LIVE by itself the moment you're lined up, so nobody sees a jump. A tap cuts immediately.

!!! tip "Tip"
    For the smoothest return, turn on [Edges](#edges) in the Overlay view and scroll to zoom into your face while you line up.

That's it. The rest of this guide covers each part in more detail.

## Recording a loop {#recording}

### When to record {#when-to-record}

Record a fresh loop just before your meeting, or at least once a day. Clothes, lighting and your room change through the day, and a fresh loop keeps your cuts seamless.

!!! tip "You can record during your meeting"
    As long as **HappyHacks Virtual Camera** (on a Mac, **OBS Virtual Camera**) is your camera in the meeting app, you can record a loop after the meeting has started. Your meeting sees you live the whole time, just sitting naturally.

    We recommend staying live for the first few minutes, while people say hello and do introductions. Then record your loop whenever it suits you.

!!! note "Your microphone is muted while you record"
    From the room check until the new loop is ready, BRB mutes your microphone, so neither its voice nor your room reaches the meeting. People still see you live. Headphones are still a good idea, so the voice doesn't fill your room.

### Before you record {#before-you-record}

When you press **Record** (button, **R** or the tray menu), a short *Before you record* card lists what makes a good loop:

!!! tip "Tips for a good loop"
    - Sit the way you will in the meeting.
    - Hold still for the first 10 seconds.
    - Keep movement subtle and natural: blink, breathe, nod slightly, glance at your screen.
    - Avoid anything memorable, like big laughs, waves, touching your face or drinking. The loop repeats, so a distinctive moment gets noticed the second time.
    - Come back to the start pose for the last 10 seconds.
    - Keep the room the same.

Turn the card off with *Don't show this again* or in [Settings](#set-recording-tips).

### Camera and room check {#room-check}

![Checking your camera and room](/static/guide/room-check.jpg)

Next, BRB looks at your picture for a few seconds, and a voice tells you what it's checking:

- **You're in view**: your face is found.
- **Lighting**: not too dark, washed out, or lit from behind.
- **Camera height**: the camera roughly at eye level, not looking up your nose or down on your head.
- **Distance and framing**: not too close or too far, head and shoulders in the picture.
- **Nothing moving behind you**: no people, pets or screens moving in the background, because they'd repeat in the loop.

Each row turns green once it's fine, and recording starts by itself when everything is. If the framing is off, **Zoom to me** or **Adjust by hand** fixes it with [Meeting zoom](#meeting-zoom) instead of moving the camera. **Record anyway** skips the rest; untick *Check before each recording* to skip the check altogether.

### Loop length {#loop-length}

![Getting ready, with the loop length slider](/static/guide/loop-length.jpg)

While BRB waits for you to get comfortable, a **Loop length** slider sits on the picture: 1 to 10 minutes in 30-second steps, 1 min 30 s by default. When you're ready, press **Enter** or **Space** (or **Start recording**) and the countdown begins. The length is remembered, and *Settings → Recording* has it too.

!!! tip "Tip"
    Longer loops repeat less often, so they're harder to spot in a long break.

### While recording {#while-recording}

![Recording: hold still for the start pose](/static/guide/recording.jpg)

| Time (90 s loop) | What you'll see | What to do |
|---|---|---|
| Getting ready | "Get comfortable – press Enter or Space when you're ready" | Take your time; set the loop length |
| 3 s countdown | "Get in your start pose" | Settle into a comfortable, centered position |
| 0–10 s | **HOLD STILL** + movement meter | No big head or body movement; this becomes the loop's first frame and your silhouette |
| 10–80 s | "Recording – move naturally" | Look at the screen, nod, blink, look like you're listening |
| 80–90 s | "Step back into your silhouette" + first-frame thumbnail + **Match %** | Line up with the silhouette and copy your starting expression; it **glows green** when you're back. Hold still |

The badge shows **● REC** with the time. Press **R** again or **Esc** to cancel (nothing is saved), or **E** to end early and go straight to the final stretch.

**Spoken guidance:** a voice talks you through it: getting ready, the countdown, when to hold still, when to relax, halfway, when to return to your starting position, and when you're done. Pick the voice or turn it off in [Settings → Voice](#set-voice).

### How the loop is made {#stitching}

BRB writes the loop while you record, so it's ready a moment after you finish. It finds the frame in the final seconds that best matches the first, ends the loop there, and adds a few motion-matched bridge frames if needed, so the restart is invisible. A small progress window shows while that happens and cuts are paused for a moment.

The loop starts at its first frame the first time you cut to it, then keeps playing in the background, so later cuts pick it up wherever it is. Loops never contain sound.

### Your loops {#loops}

The **Loops** list in the right panel shows each loop with a thumbnail: **Use** picks the one that goes on air, **Rename** and **Delete** do what they say. A ⚠ means the room's light has changed too much since that loop was recorded for BRB to [match it](#set-light-match); record a new one.

## Cutting in a meeting {#cutting}

![The main window, LIVE and in sync](/static/guide/main-window.jpg)

### LIVE and LOOP {#live-loop}

The badge at the top of the right panel says what your meeting sees right now: **LIVE** (green) or **LOOP** (apricot). The preview shows it too, with a pulsing **ON AIR** sign and a border in the same colour.

### The cut button and F9 {#cut-button}

- **Tap** (button, **F9**, or **Space** while BRB is in front): cut immediately.
- **Hold**: BRB waits and cuts by itself the moment you're in sync; let go first to cancel.

The button wears the colour of where you're cutting *to*. **F9** works while your meeting app is in front.

### The sync meter {#sync}

**Sync** shows how seamless a cut would be right now. Green means you're lined up with the loop. See [Lining up](#lining-up) for help getting there.

### Rehearse a cut {#rehearse}

**P** (or the button under the cut button) plays the cut in the preview exactly as the meeting would see it, lighting match, watermark and all, then goes back to normal. Nothing changes on air.

### Your microphone {#mic}

While the LOOP is on air, BRB **mutes your microphone** so nothing you say and no background noise goes out, and unmutes it the moment you cut back to LIVE. It also mutes it while you record a loop, and for a moment whenever BRB plays a sound (a voice line or chime), so the meeting never hears BRB.

It only touches microphones that were unmuted, and if BRB is ever closed unexpectedly while muted, your mic is restored the next time it starts.

**If your microphone gets turned back on** while the LOOP is on air (in your computer's settings, or with a headset button), BRB mutes it again within a couple of seconds and asks what you'd like. **Keep it muted** is the default.

!!! warning "Unmuting on the LOOP"
    To play a recorded talk on purpose, choose **Accept Risk and Unmute in LOOP**, or press **Unmute mic** in the status bar. While the LOOP plays, the meeting thinks you're away, so anything your microphone picks up goes out to everyone. It applies just this once: muting again or going LIVE ends it, and BRB asks again next time.

### Watermark {#watermark}

![The LOOP on air, with the BRB watermark](/static/guide/loop-on-air.jpg)

The **BRB Watermark** switch adds a "BRB · Be right back" watermark to what your meeting sees, only while the LOOP (or an image) is on air. It's off by default; turn it on if your organizer asks for it, or if you prefer people to know you've stepped away. While you're LIVE the preview shows it faintly: drag it to move it and scroll over it to resize it.

!!! tip "Keep it on you"
    Drag it low on your chest, say: meeting apps' background blur and virtual backgrounds replace everything that isn't you, including a watermark in a corner.

## Lining up {#lining-up}

![Not lined up yet: the loop (apricot) and you (green) are apart, and Sync is low](/static/guide/lineup-overlay.jpg)

To come back without a jump, sit where you were in the loop. BRB shows you where that is.

### Start pose and overlay {#start-pose}

Before the first cut, the loop's start pose shows as a soft apricot shape with your green outline on top. After that, the preview shows the off-air feed faded over the on-air one: the loop while you're LIVE, your camera while the LOOP is on air. Line up until the border turns green ("In sync – cut is seamless"), or just hold F9.

### Outlines {#outlines}

![Outlines only](/static/guide/outlines.jpg)

**Outlines** (O, or the switch in the panel): a green line traces you live and an apricot line traces the loop. When the two lines sit on top of each other, the cut is seamless.

### Guides and head frame {#guides}

![Guides only: the loop's head frame, eye level and face centre](/static/guide/guides.jpg)

**Guides** (G) draw the loop's **head frame** (brackets around where your head was), its **eye level** and **face centre**, plus a light grid. Put your head back inside the frame with your eyes on the line. The frame turns green when you're there.

### Edges: the finest line-up {#edges}

![Edges in the Overlay view](/static/guide/edges.jpg)

**Edges** (Beta; the switch in the panel) shows you as a few strong lines instead of the outlines: your outline, and on your head the hairline, face outline, eyes and glasses. The loop's lines are soft apricot; yours are coloured by how far each is from the loop's: faded white = **on it**, yellow = **close**, red = **off**. Lines on your head count most in the Sync score, since a head that jumps is what people notice. The *Picture* slider sets how much of you shows behind the lines.

!!! tip "Best for fine-tuning a cut"
    Use **Edges** with the **Overlay** view and **zoom into your face**. Outlines only follow your silhouette; Edges also show your hairline, eyes and glasses, so you can match the tilt and turn of your head. Scroll over the preview to [zoom in](#preview-zoom) (BRB keeps your face in the middle) and line up until your lines turn faded white, then hold F9.

![Edges and zoom together: nearly there](/static/guide/edges-zoom.jpg)

![Lined up: the lines turn faded white, the green glow and border appear, and Sync reads 100%](/static/guide/edges-lined-up.jpg)

Lined up: your lines sit on the loop's and fade to white, a green glow appears around you, the border turns green and **Sync** reads 100%. A cut now is seamless.

### Green glow {#green-glow}

When a cut would be seamless, a green glow appears around you, the same signal as at the end of recording, in the full window and the Mini Bar.

### Blur background {#blur}

On by default: softens the room behind you in the preview so you stand out. It only changes your preview; the meeting still sees your camera (or loop) as usual.

### Preview display {#preview-views}

The switch at the top (or *View → Preview Display*) picks how the preview shows the LOOP and LIVE pictures. **ON AIR** marks whichever the meeting sees, and the Mini Bar follows your choice.

#### Overlay {#view-overlay}
The default and the best for lining up: the off-air picture faded over the on-air one, as in the pictures above. *Settings → [Overlay strength](#set-overlay)* sets how strongly it shows.

#### Side by side {#view-side}

![Side by side: the loop's start pose on the left, live on the right](/static/guide/side-by-side.jpg)

LOOP on the left, LIVE on the right (*Side by side (horizontal)* in the View menu). Handy on a wide window.

#### Stacked {#view-stacked}

![Stacked: the loop above, live below](/static/guide/stacked.jpg)

LOOP above, LIVE below (*Side by side (vertical)* in the View menu). Handy when the window is tall and narrow.

### Zooming the preview {#preview-zoom}

![Scroll to zoom: BRB zooms around your face](/static/guide/preview-zoom.jpg)

Scroll over the preview (or **+** / **−**) to zoom in on yourself; BRB zooms around your face, so it stays in the middle. **Esc** shows the whole picture again. This changes the preview only: the meeting always gets the whole picture.

### Meeting zoom {#meeting-zoom}

![Meeting zoom: before and after Zoom to me](/static/guide/meeting-zoom.jpg)

*View → Meeting zoom* changes what the **meeting** sees, live and on the LOOP alike: **Zoom to me** frames you automatically, **Adjust framing…** lets you set it by hand, **Off** shows the whole picture. Useful when the camera is too far away. Buttons, text and messages in BRB's window stay their normal size.

### Focus dot {#focus-dot}

*View → Focus dot* puts a small dot on your desktop. Look at it while recording; it comes back to the same spot when you use that loop, so your eyes are where they were, and it turns green when a cut would be seamless. Drag it anywhere. It's never shown in screen sharing.

## Images instead of a loop {#images}

![The Images gallery](/static/guide/images-gallery.jpg)

Sometimes a still picture is better than a loop: you're leaving for longer, or you'd rather people know you've stepped away. The **Images** gallery under the Loops list holds:

- **BRB card**: a ready-made "Be right back" card (built in).
- **Upload**: any picture of your own (*Add → Upload an image…*).
- **Camera shot**: a photo from your webcam after a 3-second countdown.
- **Loop still**: a frame from the selected loop.
- **Banner**: a "Be right back" banner on the selected image.

Select one and click **Use**, then cut to it like a loop. An image counts as LOOP time, the [watermark](#watermark) works the same way, your mic is muted, and blur is turned off.

![The BRB card on air](/static/guide/brb-card.jpg)

!!! warning "Zoom, Teams and Meet can hide a picture with no person in it"
    Their background blur and virtual backgrounds replace everything that isn't a person, so a card or empty-room photo can come out blurred or replaced. Images like that are marked **no person** and BRB warns you before you use one. The fix is a picture with you in it: a camera shot or loop still. Turn on the [watermark](#watermark) so people know you've stepped away; it sits on you, so background effects leave it alone. (*Add → "Be right back" banner* puts a larger banner across your chest instead.)

![A loop still of you on air, with the BRB watermark](/static/guide/still-watermark.jpg)

## The Mini Bar {#mini-bar}

![The Mini Bar](/static/guide/mini-bar.jpg)

A compact always-on-top window to park beside your meeting: just the preview, with the ON AIR sign, a small **Cut** button, **Full view**, and the sync meter along the bottom. **F10** (or **M**, or *View → Mini Bar*) switches between it and the full window.

- **Move it**: drag the BRB mark or the picture.
- **Resize it**: drag an edge or corner. It keeps its shape and remembers its size.

## The main window {#window}

| Area | What it does |
|---|---|
| **Toolbar** | *Settings*, *Setup Guide*, *View* (preview display, overlay options, Meeting zoom, Mini Bar, text size), the preview view switch, your free time or license. |
| **Preview** | Your camera and loop, with the ON AIR sign, outlines, guides and sync. Scroll to zoom. |
| **LIVE / LOOP badge** | What the meeting sees right now; **● REC** with the time while recording. |
| **Sync** | How seamless a cut would be right now. |
| **Switches** | Outlines, Edges (Beta), Guides, BRB Watermark, Blur background. |
| **Cut button** | Tap to cut now, hold to cut when in sync. |
| **Record loop (R) / Mini Bar (F10)** | Record a new loop; switch to the Mini Bar. |
| **Webcam** | Which camera is your live feed. |
| **Loops** | Your loops: *Use*, *Rename*, *Delete*. |
| **Images** | The BRB card, uploads, camera shots and loop stills: *Add*, *Use*, *Rename*, *Delete*. |

![The panel hidden: the picture gets the whole window](/static/guide/panel-hidden.jpg)

The panel icon at the top right (or **Ctrl+\\**) hides the right panel to give the picture the whole window; the cut button and main shortcuts then sit on the picture. The tray icon (by the clock) has the main commands too, plus a webcam picker and Install/Remove camera.

**Hidden from screen sharing:** BRB's windows are excluded from screen capture, so when you share your screen viewers see what's behind them. This also hides them from your own screenshots. Turn it off in [Settings → Privacy](#set-hide-share).

## Hotkeys {#hotkeys}

**F9** and **F10** work while your meeting app is in front (on a Mac, **fn+F9** / **fn+F10**, with [Input Monitoring](#install-mac) allowed). The others work while a BRB window is focused.

| Key | Action |
|---|---|
| **F9** | **Tap** = cut now. **Hold** = cut when in sync |
| **F10** | Switch between the full window and the Mini Bar |
| Space | Same as F9 |
| M | Same as F10 |
| R | Record a loop; press again (or Esc) to cancel a recording |
| E | End the recording now (final stretch) |
| P | Rehearse a cut |
| O | Show or hide the outlines |
| G | Show or hide the guides |
| + / − / Esc | Zoom the preview in / out / whole picture |
| K | Next webcam |
| C | Calibrate the room (optional) |
| Ctrl/Cmd + / − / 0 | Larger / smaller / reset text |

## Free time and license keys {#license}

- **Free:** every computer gets **30 minutes of LOOP time** in total. The clock runs only while the LOOP (or an image) is on air; the live camera, recording loops and everything else are never limited.
- **Running out:** when 5 minutes are left, BRB tells you (out loud and in a note on top of your meeting) and switches from the Mini Bar to the full window. When the free time runs out while your LOOP is on air, you aren't cut off mid-meeting: the preview gets a pulsing red outline, and you have time to get a license key or cut back to LIVE yourself. In the last minute BRB cuts back to LIVE the moment you're in sync, so nobody sees a jump.
- **Unlimited:** a license key from [brb.happyhacks.io/license](https://brb.happyhacks.io/license): **$6.99/month billed yearly** ($83.88) or **$9.99 month to month**. Both renew automatically; cancel any time on your account page to stop the next renewal. All payments are final: no refunds or partial refunds. **Holiday special:** order the annual plan by December 31 and your first year is **$4.99/month** ($59.88).
- **Applying a key:** click **Get License Key** (or [Settings → License](#set-license)), paste the key, click **Apply**. A key works on one computer; to move it, use your account page or contact support.
- **Internet:** BRB checks your free time or license with brb.happyhacks.io, so the LOOP needs an internet connection to go on air. If the connection drops while it's on air, it stays on until you cut back to LIVE.

## Settings {#settings}

![Settings](/static/guide/settings.jpg)

Open **Settings** in the toolbar. Settings are grouped in sections you can open and close.

### Text size {#set-text-size}

Makes text smaller or larger in every BRB window, from 85% to 175%. Also **Ctrl/Cmd +** and **Ctrl/Cmd −**, with **Ctrl/Cmd 0** to reset. On a Mac, text starts at the system's standard size.

### License & help {#set-license-help}

#### License {#set-license}
Your free time left or license status. **License key…** applies a key; **EULA** and **Privacy Policy** open those pages. **Link this computer to my account** shows this computer on [your account page](https://brb.happyhacks.io/account), where you can move your key to a new computer yourself.

#### Help {#set-help}
**Contact support**, **Open log folder** (for sending a log to support) and **Setup guide (online)**, this page.

### Privacy & watermark {#set-privacy-watermark}

#### Hide BRB's windows from screen sharing {#set-hide-share}
On by default. Viewers of a screen share see what's behind BRB's windows. Turn it off if you want to share or screenshot BRB itself.

#### Send crash reports automatically {#set-crash}
Only technical details of an error (no video, pictures or files). Off: BRB asks first.

#### Watermark {#set-watermark}
Show the BRB watermark to the meeting while the LOOP is on air, with a **Size** slider and **Reset position and size**. See [Watermark](#watermark).

### Cuts & preview {#set-cuts-preview}

#### Crossfade {#set-crossfade}
A soft 0.3 s crossfade on cuts. Off = hard cut.

#### Match the loop to the room's lighting {#set-light-match}
On by default. Adjusts the loop's brightness and colour to how your room looks now (your live picture is never changed), so a cut doesn't jump if the light has changed since you recorded.

#### Alignment guides {#set-guides}
Show the [guides](#guides) in the preview (G).

#### Outlines {#set-outlines}
Show the live and loop [outlines](#outlines) (O).

#### Scene change warning {#set-scene-warning}
Warns if the camera, the background or your clothes changed since the loop was recorded, so you know to record a new one.

#### Recording tips {#set-recording-tips}
Show the [Before you record](#before-you-record) card before each recording.

#### Overlay strength {#set-overlay}
How strongly the off-air feed shows over the on-air one in the Overlay view.

### Recording & voice {#set-recording-voice}

#### Loop length {#set-loop-length}
60–600 seconds, default 90. Also on the [loop length slider](#loop-length) before each recording.

#### Spoken guidance {#set-voice}
A voice talks you through the room check and the recording. Pick a **Voice** and **Play sample** to hear it.

#### Chime on cuts {#set-chime}
A soft chime when you cut to LOOP or back to LIVE.

BRB mutes your microphone while the chime plays, so the meeting doesn't hear it.

#### Check before each recording {#set-room-check}
The [camera and room check](#room-check). Switched on and off from the check itself.

### Hotkeys {#set-hotkeys}

Shows your cut and view keys (**F9** and **F10** by default). On a Mac, **Open settings** opens Input Monitoring.

### Camera {#set-camera}

#### Finding you in the picture {#set-finding-you}
BRB uses **AI person detection** (Google's MediaPipe selfie segmentation, the kind of model video-call apps use for background blur) to find you in every frame. It needs no setup, works in any room and with any webcam, and copes with lighting changes. **Calibrate room** is an optional fallback, used automatically only if the AI model can't run on a PC: lean or step slowly to the side the banner asks for while it learns what the empty room looks like.

#### Start BRB when Windows starts {#set-startup}
Opens BRB minimized when you sign in, so your meeting app always gets a real picture from the virtual camera.

#### Virtual camera {#set-virtual-camera}
Shows whether the HappyHacks Virtual Camera is installed, with **Install** to add or repair it (on a Mac: OBS Virtual Camera, with **Get OBS Studio**). See [The HappyHacks Virtual Camera](#virtual-camera).

### Updates {#set-updates}

Your version, **Check now**, and **Restart to update** when an update is ready. See [Updates](#updates).

## Troubleshooting {#troubleshooting}

### The meeting shows "Camera starting…" {#camera-starting}

BRB isn't running. The virtual camera shows a neutral dark picture whenever BRB is closed: deliberately generic, never a frozen frame of you. Open BRB, or turn on [Start BRB when Windows starts](#set-startup).

### My camera isn't in the meeting app {#camera-missing}

Choose **HappyHacks Virtual Camera** (Windows) or **OBS Virtual Camera** (Mac). If it isn't listed, open *Settings → Camera* and click **Install**, then restart the meeting app.

### No webcam found {#no-webcam}

BRB keeps running without one and says so. Plug in a webcam and pick it under **Webcam**. If BRB seems stuck, send your log to support (*Settings → Help → Open log folder*).

### The cut isn't seamless {#not-seamless}

Hold F9 instead of tapping, and use the [outlines and guides](#lining-up). If the room has changed (light, background, clothes), record a new loop.

### Hotkeys don't work on a Mac {#mac-hotkeys}

Allow **Input Monitoring** for BRB (see [Mac](#install-mac)); after an update, switch it off and on again.

### The HappyHacks Virtual Camera {#virtual-camera}

A small DirectShow camera filter (64- and 32-bit) installed in `C:\ProgramData\BRB`, built from [softcam](https://github.com/tshino/softcam) (MIT) with its own name and ID, so it never clashes with OBS or other virtual cameras. The installer adds it, and BRB installs or updates it by itself when needed (Windows asks for permission). On Windows BRB always uses it, never OBS.
