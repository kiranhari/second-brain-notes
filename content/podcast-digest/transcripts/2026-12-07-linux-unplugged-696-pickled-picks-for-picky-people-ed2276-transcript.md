---
title: "696: Pickled Picks for Picky People (Transcript)"
podcast: "LINUX Unplugged"
date: 2026-12-07
method: rss-transcript
---

Chris: Hello, friends, and welcome back to your weekly Linux talk show. My name is Chris.
Wes: My name is Wes.
Brent: And my name is Brent.
Chris: Hello, gentlemen. Well, coming up on the show this week, your Crazy Unplugged
Chris: program is doing a pick blowout.
Chris: We've got too many great picks and not enough shows. The year is almost over for us.
Chris: Plus, Brent found his mailbag, and it was stuffed. So after our pickpalooza, it's a feedback frenzy.
Chris: And then we're going to round out the show with some great picks,
Chris: some boosts, and a lot more. So before we get to that, let's say hello to those,
Chris: who showed up on a Tuesday, on a Sunday in our Mumble Room. Hello, Virtual Lug. Hello.
Mumble: Happy holiday, Chris. Hey, Wes, and hello, Brent.
Wes: Hello.
Chris: Thank you for being here. Also, thank you to our friends over at Defined Networking.
Chris: Go to defined.net slash unplugged and meet Managed Nebula from Defined Networking.
Chris: Built on the open source mesh VPN, open source, I guess when it's a mesh and
Chris: it's a VPN, it's an open source VPN. And we love it.
Chris: There's a lot of reasons to love Nebula. It is rock solid.
Chris: And I was just reading reviews from users this weekend. It's awesome.
Chris: I saw a lot of people talking about how they're using it on Raspberry Pis to
Chris: thousands of servers. I mean, it was originally created for Slack.
Chris: And it's worldwide. It's strong. It's fast. It's direct. It's encrypted connections.
Chris: No central VPN or gateway becoming your bottleneck.
Chris: And with Manage Nebula, they handle the tedious stuff like certificate rotation.
Chris: so you retain the option to own and host your own lighthouse and they can manage
Chris: some of the hard stuff less maintenance more resilience,
Chris: real control that's what i want when i'm setting up my network nothing else
Chris: offers nebulous level of resilience speed and reliability get started 100 hosts
Chris: absolutely free no credit card required just go to defined.net slash unplug
Chris: check it out then get a defined,
Chris: redefine your vpn experience today now just a spot of housekeeping.
Chris: It is down to the wire to vote on the Holiday Home Lab.
Chris: Maybe get a submission in if you can. We have the countdown on the website,
Chris: holiday.jupiterbroadcasting.com. Go help out your fellow listener with a thumbs up.
Chris: Next week, it's here. It's the Holiday Home Lab.
Chris: That'll be our last live episode of the year. Of course, we'll have some more
Chris: stuff in the feed for you. Of course.
Wes: I don't know if you boys have been peeking. I have only, Justin,
Wes: that I've been sort of reviewing and approving things to make it to the public
Wes: side. There's a lot of really good home labs.
Chris: I like the public gallery this time because it lets me get a head start.
Chris: You know, I can just go view and every couple of days see what's in there and,
Chris: you know, just take a look. And there's some good ones, some funny names.
Chris: And there are labs of all sizes and shapes. So tiny labs, big labs,
Chris: messy labs, clean labs. They're all in there. holiday.jupiterbroadcasting.com.
Chris: Please do go submit your home lab because we love going through those.
Chris: It's one of our absolute favorite episodes of the year.
Chris: But with that, it is time for our end of year pickpalooza.
Chris: We have way too many picks. Your crazy unplugged program is doing an end of year blue light sale.
Chris: We're calling it a pickpalooza. We've got too many.
Chris: And we wanted to start with one that is just silly and fun.
Chris: It hasn't made it into our pick segment yet, but it should have by now.
Chris: It's called Bootvine. Bootvine. Did you see this one?
Wes: Oh, it's so good. GPL3 written in Rust.
Chris: Okay. All right. All right.
Wes: And it just shipped as a NixOS module in the 2611 release.
Chris: Very nice. So I would describe this as what Linux boot should have always looked
Chris: like my entire lifetime, and I don't understand why it's taken this long to
Chris: bring this into my life. That's how I would describe this.
Wes: Like if you always thought, ah, Plymouth is technically cool that I can get
Wes: this, you know, no flash, just like animated boot sequence.
Wes: But what happened to all my nerdy details? I would say Bootvine is like a total 180 from Plymouth.
Chris: I always like seeing the boot details, and that, you know, has remained to be
Chris: the, that's just the most plain, basic way to look at this. But this is a live
Chris: tree of the service manager jobs on the console for systemd or openrc,
Chris: And it's in the spirit of Nick's output monitor. So you have vertically scrolling
Chris: kernels and service status messages in the boot message.
Chris: And it has like a hierarchical tree of dependencies as they're loading up and
Chris: as they're working in a little check when they load. It just is so good.
Chris: Am I describing the visualness of this properly?
Chris: You know, it feels like I'm not. But it's.
Wes: Yeah, what's great is it knows about, especially now that like a lot of the
Wes: boot stuff is all system D.
Wes: It knows about the actual boot order and independency. So it can show you as
Wes: a tree, as Chris is saying.
Wes: So if you've seen like Nick's output monitor or a build thing that shows you
Wes: a tree of all the dependencies, it looks like that.
Wes: But it's actively showing you how many systemd targets are starting,
Wes: which thing you're waiting on.
Wes: It also has support for like answering Lux passphrases if you need to do that.
Chris: Oh, good.
Wes: It can show why a unit failed if a unit does fail. Also, if you have a KMSCon,
Wes: which we've talked a little bit about on the show, it can use anti-alias true
Wes: type fonts, true color. You can use like a nerd font with extra icons.
Chris: You can have your Starship stuff in there.
Wes: It gets really fancy. It is a lot. I will say, it is a lot.
Wes: I mean, I turned it on and was quite... Yeah, I experimented with it in a VM. That was really easy.
Wes: But I thought, well, it's just
Wes: an option now. So yeah, and it looks really good. But boy, it is a lot.
Chris: I don't know if it's that easy, right, Brent? I mean, I don't know if it's that easy.
Brent: Yeah, it turns out it's quite fresh. So you need a lot of fresh stuff.
Brent: But I did get, you know, with a clanker around that. And 28 minutes before the
Brent: show, I decided to try this.
Brent: And it is awesome, I have to say, especially on, like, some real hardware.
Brent: It was really, really cool to get extra, like, visibility into what's going on under the hood.
Brent: Although I have a complaint on my hardware. It goes too quickly,
Brent: and I'd like a slow down, please button.
Chris: Oh, well, you're welcome to try it on any of my systems.
Brent: Oh, okay. All right. All right.
Chris: I see it's also packaged for Arch and of course they released the source.
Chris: If you do have KMSCon, it really does look quite good, especially with the nerd fonts.
Chris: This is the prettiest, most technical boot I have ever seen in my life.
Brent: PJ has a question in the chat. He says, I wonder if it does shutdown too.
Brent: I need to know why every system I have hangs on shutdown.
Chris: What?
Brent: And it also does hibernate as well. So dig in there.
Wes: PJ. It seems very well thought out. It isn't just the MVP of like,
Wes: oh, we could do this. This has been banged on for a while.
Chris: I love that Pige is just living life with all his systems that hang on shut
Chris: down. And he's just like, this is normal. This is how it works.
Wes: Who would ever need to shut down quickly?
Mumble: Literally all of them.
Wes: Painful.
Chris: All right. So that's Boot Vine. Of course, we'll put a link to this in the show
Chris: notes. Like Wes said, GPL3 and Rust.
Chris: It is fun on real hardware. And it is bootiful. All right, gentlemen.
Chris: Should we talk about Brush?
Wes: Pick number two.
Chris: Yeah, Brush. A Bash and POSIX compatible shell written in Rust. Surprise, surprise.
Brent: Is this going to be a theme?
Chris: Hey, we don't tell them what to develop it in. We have nothing to do with that.
Wes: Don't pick based on that.
Chris: It does seem to be very popular right now. So what is Brush, Wes?
Wes: Yeah, well, it's basically Bash in Rust, but done a fancy modern way.
Chris: And compatible, it says.
Wes: It's crazy compatible. 96% of the upstream Bash completion test suite,
Wes: and they have like 3,600 different compatibility tests, are all passing.
Wes: It's not perfect, but the end-to-end stuff they do includes running FCF,
Wes: Twin, Starship, Zoxide, and NVM. So
Wes: a suite of common things that are not uncomplicated Bash programs, right?
Wes: And what's really neat about it is it's sort of written as a core and a library first.
Wes: It also includes a parser. So it's really taking like a sophisticated,
Wes: modern development approach to how you could do this.
Wes: So already things like Zed and OhMyPy are using it to parse shell commands because
Wes: it comes with, just as a crate you can use in a program, a nice little parser.
Wes: Or if you're writing something and you need to go run like a shell or something,
Wes: instead of having some, you know, third-party library that tries to copy what
Wes: Bash does, this is already implementing Bash. So you can just get all the same
Wes: globbing behavior. It's going to run like Bash runs, at least up to that compatibility amount.
Wes: And you can just use it as a first-party library instead of having to shell out to an actual shell.
Chris: Okay. Okay, that does make some sense. And you've got to wonder,
Chris: Countdown, until Canonical ships this.
Wes: You do have to wonder.
Chris: It's also really tiny. The package binaries are – the biggest ones here are the Linux ones.
Chris: And they're 2 megs.
Wes: Right. Small, easy to get started with. You can just Nix run it if you want
Wes: just to try it, right? Because it'll just pop you into Bash cell.
Wes: It has support, so it could be your everyday shell if you want.
Wes: They're also working on some experimental extra ZSH style things,
Wes: some terminal shell integrations for stuff like VS Code or iTerm or other supporting terminals.
Wes: None of that's on by default, so you get something that just looks and reads
Wes: like Bash out of the box, but you can kind of progressively upgrade it as well.
Chris: Okay, our next couple are a theme that I think we're seeing develop,
Chris: even in the Linux community, and that is local transcription,
Chris: even CPU-based, is getting good enough that we're starting to see a series,
Chris: of desktop applications designed to enable transcription on your desktop.
Chris: We recently talked about the one from… Yeah.
Wes: Mina from Canonical. We talked about Hex as well.
Chris: Yes, right, Hex as well, which I've been… From.
Wes: The folks behind.
Chris: OpenCode. I've been using the mobile keyboard for.
Chris: The Hex mobile keyboard has been really good. I think its voice dictation is
Chris: better than the iOS stuff. So we have another one on this list.
Wes: Yeah. Actually, we have two.
Chris: Yeah, we do.
Wes: Because I couldn't help myself.
Chris: No, no. I think they're of a theme. I think it's interesting.
Wes: Yeah. So first we got Quoth.
Wes: Press a hotkey, speak, and Quoth puts the transcription where you're typing.
Wes: Speech recognition that stays on your machine.
Chris: And Wayland compatible.
Wes: Yeah, it is only targeting Wayland. Python actually so not Rust see we have
Wes: a little diversity GTK4 using Whisper underneath and listener Sam submitted it to us so thank you Sam.
Chris: Got a nice website oh and I like the UI for it too actually,
Chris: That's pretty good. I like that these are all taking a different approach to this problem.
Wes: That is what's kind of fascinating. It uses the desktop portal.
Wes: So that's one version, right? We've seen that Hex take one approach,
Wes: Mina take one approach, and then the next one we're going to talk about,
Wes: TuxTalk, takes its own approach.
Wes: So we're seeing different ways of solving the same problem, which is like we
Wes: have really good models for doing this kind of dictation and getting the actual
Wes: audio converted to text, and now a lot of what's left is just actually doing the plumbing.
Wes: And there's more than one way to do that, which is where, like,
Wes: I don't know if you should use one of these or the others, but it may be worth
Wes: trying a few of them because,
Wes: one approach may work better for you depending on, like, how you want to use
Wes: it, what security boundaries you want to have, how deeply it should be integrated
Wes: or how much of, like, a third-party thing it is.
Chris: Could come down to the interface.
Wes: It could come down to the interface.
Chris: And that one is available as a flat pack. All right. So Tux Talk. Hold a key.
Chris: Talk. Let go. Your words show up wherever your cursor is. Free voice dictation
Chris: for Linux. It runs offline. and it works on Wayland.
Chris: It used to be called TalkType and now it's called TuxType and they have an example
Chris: here on their GitHub of it going into, I think like a LibreOffice document or
Chris: something like that. And again, another take on the UI where you can kind of see the waveform.
Chris: Everybody's doing like some different representation to show that it's registering the talking.
Wes: Which is fun too because you get different experiments to see like,
Wes: well, what do we like in terms of the affordances around this new feature of
Wes: the desktop? This one's MIT.
Wes: Quote is GPL3. Both are in Python actually.
Chris: Okay.
Chris: We have Hex, we have Mina, we have TuxTalk, we have whichever the last one was
Chris: that I've already forgotten.
Wes: Quoth.
Chris: Quoth, thank you. We have a plethora of options here, Brent Lee.
Chris: Are you down to try one of these and tell us what you think?
Chris: Because I have been using Hex.
Chris: I also think the Canonical one is very good.
Wes: Yeah, I'm using Mina. I've got it. I don't know if I've pushed it yet,
Wes: but I made a little flake for it. So you can run it easily on Nix OS and Plasma.
Chris: I don't know if you recommend it, but I'm really enjoying it.
Chris: and i think brent would really.
Wes: Like yeah it's really nice.
Chris: Super good for brain dumps um all you know also good for llm prompts and that
Chris: kind of stuff or even just quick telegram replies.
Wes: Trying to dictate something that you can then clean up or have something else
Wes: clean up i will note tux talk is interesting because you don't have to configure
Wes: any shortcuts or that kind of stuff because it it talks right to your keyboard
Wes: it like sends it pretends sort of pretends to be a keyboard.
Chris: Oh i like that so.
Wes: It's not and then it works on gnome kde cosmic sway hyperland some of these
Wes: have limitations around like it only supports wl roots based things or you know
Wes: that can depend a lot on what injection method you actually use which they all use a different one.
Chris: I've had hex blow out my clipboard once or.
Wes: Twice i think they're working on a new way to do it that won't have to rely
Wes: on the clipboard but i think that's experimental tux but yeah tux talk is talking
Wes: taking another one uh another totally different approach.
Chris: I think you should try one of them i think you'd i think you'd find it especially
Chris: like on a modern framework i think you'd find it surprisingly useful because
Chris: I'm running on like my 2017 workstation and it's been really good and I've tried
Chris: it on newer laptops and it's even better.
Brent: It's a feature I remember looking for, like, I don't know, two years ago, I really wanted this.
Brent: I think what I would love is, like, a meta package that just installs all of
Brent: them, then I can try them all at the same time.
Brent: I don't know if that's a smart idea or a bad idea, but this is definitely something I'll try.
Chris: I've been impressed how good they've gotten these even on CPU only using my
Chris: webcam microphone which isn't even pointed at my face or even really close to
Chris: my face in a semi noisy environment,
Chris: I've tried these and they've been pretty decent not always 100% when you've
Chris: got like another video playing but they're even pretty good at ignoring the
Chris: noise the computer is making.
Wes: I've been pleased with that too the fan's kicking up, I'm not that close to
Wes: it the microphone on here isn't great but it's still totally usable Yes.
Chris: So that impressed me. You don't have to have a fancy setup. You can just use
Chris: the microphone built into your webcam.
Wes: It's something we've desperately needed as it's so great to see these developing
Wes: and not just a single implementation or from one shop. It's like the true open
Wes: source sort of like a forest of things.
Chris: And local, private.
Wes: Yeah. You don't have to rely on a cloud.
Brent: It looks like PJ has a sneaky pic here in the chat. He says he's been using
Brent: Speed of Sound, which is another one of these.
Chris: Okay.
Brent: On his frame of all places.
Chris: I haven't heard of, is this another dictation app there, PJ?
Mumble: Yep, just happened to find it in Discover. Just looking for something on the
Mumble: flat, you know, as a flat pack.
Mumble: And it works fine. You can download whatever, like, version of Whisper you want
Mumble: to use. And it was fast enough, got the job done.
Chris: Oh, yeah, I kind of like the interface, too. Nice.
Wes: And then it's read me links to more VoxType.
Chris: Yes. Oh, now VoxType I have seen.
Wes: And then SuperWhisper.com.
Chris: Ooh, SuperWhisper.
Wes: Voice to text for the desktop, you made your own.
Chris: Man. Wow, there's a lot of this. Like I said, there's just been an explosion
Chris: in just the last few months of this.
Chris: All right. Grimroy? Grimroy.
Wes: Grimmery.
Chris: Boy, I wasn't even close on that.
Wes: Yeah. Actually, if you want to try it, I've got it running and you could poke at it on the land.
Chris: Oh, yeah? Oh, yeah? Give it a try. You got an URL for me somewhere?
Wes: Yeah. I pasted it in our little shared chat with old Brimley.
Chris: I see it. I see it. I'll bring it up. So you've got this running on your laptop there?
Wes: Yep. that's because it also I found because it was recently packaged in NixOS,
Wes: so it was really easy to get going but it's a self hosted home for ebooks comics
Wes: and audio books that can talk to your e-reader.
Chris: Oh I do like the interface so far.
Wes: It does Kobo and KO Reader Sync OPDS catalog for compatible readers so maybe
Wes: you got one of those cool cross point devices you could definitely hook one of those up with this.
Wes: AGPL3 it's a Java back end with a node front end and listener and And NixNerds
Wes: member CraftNix packaged it for NixOS 2611. That's how it ended. Very cool.
Chris: Okay, so I think the standouts from Audio Bookshelf for me are OPDS support,
Chris: Kobo, and CoReaderSync.
Chris: That's pretty nice. And the fact that you can email books in there.
Chris: Obviously, Audiobookshelf is also more focused on audiobooks.
Chris: It does support e-books and comics, where this looks like those are more like
Chris: equal citizens in this application, which that might be more appealing to some people.
Wes: It looks pretty nice. It's got a lot of features and settings.
Wes: You can do, you know, sort of OAuth-type integrations with other services.
Wes: You can just do basic users. The API works, which is great.
Wes: It can have, you know, monitor folders for books and import them for you or
Wes: let you manually do it. And I thought the actual reading experience was kind of was was pretty nice.
Chris: Oh, that is an important element of it.
Wes: Yeah.
Chris: GPL three. Did we mention that?
Wes: A GPL three.
Chris: OK, thank you. Pretty much all the different e-book formats.
Chris: It also supports PDFs. Like I mentioned, CBRs, CBZs and CB7s.
Chris: And then for audio books, M4B, M4A, MP3 and Opus.
Wes: This one might be one I keep around for a while.
Chris: I could see that.
Wes: We talked about Jellyfin getting e-book support, and this is a lot more polished.
Chris: Well, it's purpose-built.
Wes: Obviously, you don't get the single library. Right, yeah.
Chris: Yeah, yeah. It is purpose-built.
Wes: And the latest release was two weeks ago, so it's moving too.
Chris: Thank you, Wes. I like that one. All right, I'll tell you about a pick that
Chris: I had to use in Anchor, as you might say.
Chris: I had a call, and it was kind of an important video call.
Chris: And for whatever reason, my Elgato microphone and my webcam,
Chris: I think it was a USB issue, just were not working.
Chris: So I didn't have my go-to Logitech C930 and I didn't have my Elgato USB microphone.
Chris: And I had to come up with a way to have professional looking video and audio
Chris: because as a podcaster, if you're doing a business related to podcasting and
Chris: you show up with really bad audio, it's not a great look, boys. It's not a great look.
Wes: The standards are higher, unfortunately.
Chris: Yeah, I feel like I got to show up with at least decent audio.
Chris: And I do have a headset that I think is pretty good. Not the ones that the audience
Chris: got for us, but like a quickie that I can use for meetings, you know,
Chris: that is still within the relative standards of decent.
Chris: So I hooked that thing up, but I didn't have the webcam solved.
Chris: And that's where there's a lot of ways to save this. Droid cam could have saved me.
Chris: There's a lot of ways I could have saved myself. I could have even done like
Chris: a WebRTC video session or like a video.ninja.
Chris: I wanted to try something a little different and I needed to solve the problem.
Chris: So I went into the old grab bag and I pulled out lens link lens link.
Chris: Link in that lens, guys.
Wes: Yeah, you got a lens, but it's not linked. What do you need?
Chris: You got a lens link. Lenslink.com.
Brent: It's a protocol, right?
Chris: So it works. Now, this is the thing. It works with the iPhone or the iPad, which is very unusual.
Chris: And it can show up directly in OBS Studio as a camera over Wi-Fi or USB. I did USB.
Chris: I did USB. So there's a USB plug-in called LensLink, right? And then you get
Chris: a source for LensLink and then an iPhone app that you install.
Chris: And then OBS connects to that.
Chris: You do need the OBS 32 or newer, but it does work on GNU slash Linux.
Chris: And it's really as simple as install the plug-in, set up the app,
Chris: and then connect the USB cable. And Bob is your uncle.
Chris: If that sucker, even the front-facing camera, if that ain't better than any,
Chris: frigging webcam I've ever used.
Chris: Even a nice one, like I've got this Anker one that's really nice,
Chris: and I've got this Logitech one that's really nice.
Chris: High-end, super fancy.
Chris: You know, as fancy as I could get that I knew would work with Linux webcams.
Chris: Seriously, I've tried that.
Chris: And none of them are nearly as good as the front-facing camera on the iPhone,
Chris: let alone the rear-facing cameras.
Chris: And what's brilliant about it is then you get, if you do, I did USB,
Chris: I can't verify for Wi-Fi. You get 4K 60 frames a second with this sucker.
Brent: Nice.
Chris: You can do H260. Yeah, I know, right? You can also do, if your system's up for
Chris: it, you can do HVAC. It will support that. And then it's 40% less data rate.
Chris: So maybe that'd work better over Wi-Fi.
Chris: It does support HDR. I did not turn that on. It's in beta right now.
Chris: Also, Apple Log is in beta. So if you'd prefer to do all your color correction
Chris: in OBS or Google Meet or Zoom or whatever you're using, you could.
Chris: And virtual green screen stuff's in beta.
Chris: And it's pretty great because if you're using the front-facing camera,
Chris: It can use the fricking face ID LIDAR stuff to help with the green screen stuff.
Brent: Whoa.
Chris: Right? How crazy is that? Yeah.
Brent: Whoa.
Chris: I know. I haven't tried that, but when I saw that, I was like,
Chris: that's something I'm going to have to try now that I have this set up.
Brent: Oh, it's like a whole new world now.
Chris: So cool. I mean, you know, you think about it, you could take a laptop, an internet phone.
Chris: Also, DroidCam is really good for Android. But, you know, you could,
Chris: you take Droid cam or, you know, whatever you want and you set up with,
Chris: you've got a laptop and a camera and you could, you've got a whole production studio now.
Brent: That's amazing.
Chris: You can also pick between the main lens if you're using the rear cameras,
Chris: the ultra wide lens or the telephoto. So depending on what you want.
Brent: And they make that transparent?
Chris: Well, you set it in the app. Ah, sweet. Yeah. Yeah. It's, it's not as easy.
Chris: I would love a way to be able to, I guess you'd have to add buttons to OBS or
Chris: something. Maybe there's an API.
Brent: If you had your way, you'd have like three different cameras that you can change
Brent: between and switch the lenses on the go.
Chris: I didn't try this. LensLink does support multiple cameras hooked up.
Brent: Oh, really?
Chris: I don't know how you would pull that off, but you could set up multiple.
Chris: I don't know if that'd be cheaper than just buying cameras at that point,
Chris: though, really. Maybe if you get a used iPhone, I don't know.
Chris: I don't think there's a cheaper way to solve that problem.
Brent: No.
Chris: Yeah. I guess, let me see here. I'm looking at their UI photo.
Chris: I don't see any. I didn't try it. But okay, yeah, it does have a local host
Chris: port you could connect to and set that.
Brent: Nice.
Chris: Where you can set zoom. I didn't do that, but you could. Yeah.
Chris: So that's LensLink. And then, of course, I suppose we should mention DroidCam.
Chris: And you just get it on, you get the LensLink app on the App Store.
Chris: It's a nice little interface. Shows you when you're live. Shows you what the
Chris: frame rate it's sending. All of that information.
Chris: Lock the screen. that kind of stuff or prevent the screen from locking.
Chris: Screen mirroring is also nice if you want to do that.
Brent: Looks like PJ has another sneaky pick in this category.
Chris: All right. All right. Lay it on us, PJ. What is it?
Mumble: Oh, it's been mentioned before. Telescope. That's what I used last week as well.
Chris: Oh, yeah. For cameras, too. Telescope.
Mumble: It also does USB, Wi-Fi, a lot of similar things, but no fancy LiDAR things.
Mumble: So, you know, for the Android side of users.
Chris: Mm-hmm. Mm-hmm. Thank you.
Chris: And then this is one you maybe understand why we never put it in the pick bag
Chris: officially, because it's a little ridiculous.
Chris: We're going to end on a little ridiculous. We do have a bench we could pull
Chris: from. But our last official pickpalooza blue light special is called VHSFS, video hosted storage.
Chris: And, well, I don't know why you would maybe ever use this. Maybe you could come
Chris: up with an idea. VHSFS packs a directory into a squashFS image.
Chris: so essentially it turns an mp4 file into a squash fs.
Wes: So the other way what yeah so okay so the idea is video is an excellent storage
Wes: medium on hostile third parties video hosts streaming cdns watch this video archive.
Chris: Oh i totally yeah.
Wes: And then so let's say you have a folder you need to back up so this turns that
Wes: folder into a squash fs image
Wes: and then encodes that squash fs image into solid color video frames protected
Wes: by reads on the fec forward error correction and then mounts the resulting video
Wes: file as a read-only fuse system,
Wes: so then you end up with a video that you can upload somewhere and it has enough
Wes: hopeful error correction built in that even if it kind of gets like re-encoded
Wes: or messed with it can then still be.
Chris: Read i read the sentence data is a video a folder becomes an mp4 but my brain
Chris: yeah couldn't process that.
Wes: Concept and so.
Chris: I just thought you were mounting an mp4 file maybe you could see like a directory
Chris: of stills i don't know what i was thinking this is crazy there's so many places
Chris: where you can upload a video but what does it look.
Wes: Like well they have they have an example actually if you scroll down in the
Wes: readme uh on youtube okay.
Chris: All right okay okay you got me with this one i have to say uh do i see it hot
Chris: linked right where's my where's my hyperlink text transport protocol.
Wes: Right uh under example there we go yeah.
Chris: I see it it's got to just look like garbage.
Wes: Right maximum capacity 256 gigs.
Chris: Just noise i would It looks like color snow.
Chris: But who's to say that's not art?
Wes: Yeah.
Brent: It's kind of beautiful.
Chris: What impresses me is this is a 33-second file, and it contains wget 1.250 in a 30-second file.
Wes: Haven't you always wanted to watch wget?
Chris: We just watched wget. That's crazy. Yeah, that's a good one.
Chris: wget's a good one, although I prefer curl.
Wes: Yeah. We can start judging the aesthetics of our various command line tools this way.
Chris: This is a fun one that I didn't really compute, and it's also GPL3.
Wes: Yeah, where exactly you would use it, I don't know. But the fact that this exists, it's just delightful.
Chris: Well, you use YouTube for data smuggling now, clearly.
Wes: Right.
Chris: We need to start uploading models, open source models as YouTube videos.
Chris: Take advantage of that platform, boys.
Wes: I love it.
Chris: I do too. That's really good. That, Wes, was a surprising one,
Chris: I will say. I did not expect that.
Chris: Okay, well, before we move on, let's look in the bench here.
Chris: We've got a few standouts.
Chris: I have one I want to call out. Do you have one you want to call out there?
Wes: Ooh, there's so many good ones, though.
Chris: All right. I'll call one out because it's kind of newsworthy.
Wes: I'll start with this one. Oh, yeah.
Chris: NV Driver, which is an open-source Rust driver being rewritten again.
Chris: Not a clean room as so claimed, but a rewritten version of, I guess,
Chris: the NVIDIA driver that will unlock certain capabilities that perhaps have been
Chris: otherwise blocked by NVIDIA software and firmware. NV Driver.
Chris: It says it's a clean room, open source, Rust Linux kernel driver,
Chris: but when you dig into it, maybe not so clean room, maybe.
Chris: So I don't know if I could actually vouch for that claim.
Chris: But it works on an unmodified NVIDIA user space, supports PyTorch,
Chris: some of the CUDA stuff already, Vulkan OpenGL.
Wes: Yeah, this came out a few days ago, or at least got some notoriety, rather.
Wes: Very promising. Obviously written in Rust, of course. one to watch i haven't
Wes: had a chance to try it or use it for anything yet but,
Wes: Where could this go?
Chris: All right. So before Brent pulls his pick out of the bag, you got one down there?
Wes: Yeah, well, you shared this with me earlier this week.
Chris: Uh-huh.
Wes: Okay. Radio TV sync.
Chris: Oh, good one.
Wes: Watch a game on TV with your local radio call in place of the TV announcers
Wes: automatically lined up.
Chris: This is something you've built yourself to a degree, but the idea is pretty
Chris: simple, is often the radio coverage of the sports event is preferable to the TV announcer coverage.
Wes: Indeed, yeah. Yeah, nothing against the TV coverage, but, you know,
Wes: the radio people have to paint a whole mental picture.
Chris: But you want to watch the TV. Of course.
Wes: You want the extra, you know, two-dimensional data.
Chris: So this lets you have both.
Wes: Have both, yeah. And what's clever about it is it tries to find,
Wes: like, sharp sounds, you know, like time-bound, limited-width sounds that happen in both of them.
Wes: And then it can use that to sort of automatically make its own sync points and
Wes: then figure out how much sync there needs to be.
Wes: and then it handles syncing them and then you just get one stream out of there.
Chris: Are you hearing this?
Wes: No, it doesn't provide you any stream. You got to do that yourself.
Wes: Get the local call, get the video call. That's on you to acquire legally and
Wes: all the rest. But if you do that...
Wes: You can really easily stitch them together. There's a Docker image for it.
Chris: AGPL 3.
Wes: Pretty darn neat.
Chris: AGPL 3. You see one in the overflow bag there you want to pull forward there, Brent?
Brent: I see kind of a fascinating one here. Groundwork, your to-do list, built as a town.
Brent: Every task is a building, and it grows as the work progresses.
Brent: That seems like a crazy concept to me. You guys see this one?
Chris: Yeah, I tagged this one.
Wes: Of course the tab guy would say this.
Chris: I thought of you, Brent, when I tagged this one. And this one is Sims.
Brent: But for your work.
Chris: Exactly. It's Sims, but for your task board. And as you complete them,
Chris: you build out more of your city of accomplishments.
Chris: And so the idea is, is like when a task is new, the foundation is laid.
Chris: The first things are being, you know, cast.
Chris: And then as the work is ongoing, you can see a few floors have been added,
Chris: some walls, some structure.
Chris: And then when the task is done, you've got a completed building.
Chris: And then you've got a 3D space, kind of like Sims, where you can kind of browse
Chris: around and look around at all of your complete buildings. work,
Chris: and each building is named after the project or task that you've completed.
Wes: We know Brent likes construction. He obviously has a bunch of to-dos.
Chris: Is this not up your alley a little bit? Come on.
Brent: It is like taking gamifying to a whole other level.
Chris: You get a 3D town per task board. Each task becomes its own building.
Chris: The size sets the height. The type set sets the building style.
Chris: Office, house, apartments, workshops, warehouses. The checklist progresses.
Chris: As you progress, raises the frame floor by floor. The town has day and night
Chris: traffic that follows the roads and people on the pavement.
Chris: You can have several towns, for example, personal and work could be different
Chris: towns, dependencies, things like that can be in here. You can assign people.
Chris: There can be sign-ins, admins, user accounts, and it has an MCP.
Chris: So you can have your agents do the actual updating when you complete the task or create a new task.
Wes: Fully offline, no dependencies, plain node and one HTML file.
Wes: Also live sync. Every open browser and phone updates instantly.
Chris: Oh, that's great.
Brent: That's impressive.
Chris: What do you think? Groundwork. Isn't that neat?
Wes: My only question is, do you have so much fun playing with it that you don't
Wes: actually get that much done?
Brent: I'm fine with that.
Chris: Yeah.
Chris: Okay. Yeah, that problem has been solved. It solves itself.
Wes: Okay.
Chris: We take so many photos, but how often do we actually look at them?
Chris: Well, Aura's cordless 10-inch e-paper frame changed that for my family.
Chris: The whole family stops to look at the photo.
Chris: We often chat about the memory, which has been really nice. My wife loved it
Chris: so much, she took it to her office, and I had to order one for her office so
Chris: I could bring it back home and set it back up for the family to enjoy.
Chris: And I think I'm going to be getting one for mom for Christmas, too.
Chris: Photo sharing is free and unlimited. You can add pictures through the Aura app,
Chris: iCloud, Google Photos, whatever your workflow is, and then invite family to share from anywhere.
Chris: More of your photos in more places. No power cord. Meet the new Aura Inc.
Chris: 10-inch, a compact e-paper frame that combines the look of a printed photo with
Chris: the freedom to change it, plus unlimited storage.
Chris: For a limited time, visit AuraFrames.com and get up to $40 off a selected frame,
Chris: plus additional $5 off your order with promo code UNPLUGGED.
Chris: That's A-U-R-A frames dot com and promo code unplugged.
Chris: Support the show by mentioning us at checkout. Terms and conditions apply.
Wes: Well, we're not stopping with the pics. Oh, no. We've been a bit negligent.
Wes: We've got some mail to get to. You know, when the mailbox starts getting stuff
Wes: so full that the postman gets upset at you and you can't really fit it in there.
Wes: Yeah, it leaves a note. We were kind of in that situation. So we've got a whole
Wes: feedback frenzy, a whole bunch of stuff that we picked out of there.
Wes: First up is Alex May.
Chris: Alex is kind of getting in on the pick theme a little bit, too.
Chris: He's talking about Bubbleworks in here, which...
Wes: Yeah, so Alex writes, I work freelance in live TV, and I've always been a frustrated
Wes: coder who couldn't code.
Wes: Cloud Code finally changed that, and the first thing I wanted to build was something
Wes: I've been annoyed by for years.
Chris: Play it on us, brother.
Wes: A cart player. I'd love to know what you'd want from a cart player on Linux
Wes: and what you use on the show today.
Wes: And this is where Bubbleworks comes in. And it's Alex's open source Rust,
Wes: soundboard for instance things and clips. Windows first. He's working on Mac
Wes: OS and asking what a Linux port should do.
Chris: Can we take a moment? Recently, we have bestowed upon the show and the rest
Chris: of the world two new soundboards that work on Linux.
Chris: And anybody that knows the history of JB knows that this has been an ongoing
Chris: thorn in our side. We have taken a crack in the community at building our own
Chris: at one point. But software was a lot harder to make back then.
Chris: And now we have two out there. And Bubbleworks looks really,
Chris: really good. So a cart player is essentially a soundboard. Back in the day on
Chris: the Ragea, they called them carts.
Chris: And you could have different carts with different sets of sounds on them.
Chris: And so Bubbleworks plays audio from a wall of carts.
Chris: So you have a wall of sound essentially to play. And it supports light and dark mode.
Chris: the thing though that i think is really good in here besides all of the format
Chris: support which is really nice to see because you do need a wide range.
Wes: Og vorbis your favorite.
Chris: Something most of them miss and this one is incorporated bubble works is a detailed
Chris: clip editor because a lot of the times the clips you get are not actually fit
Chris: for air quite they need maybe some fading or cutting or something like that.
Chris: And man, it has that built into a tee.
Chris: It really looks good. This is maybe one of the best I've seen in a long time.
Chris: Very exciting about this. This is like of the show. This is the personal pick
Chris: that could be a game changer for me.
Chris: I think the one thing is these may be skating to where the puck should have
Chris: been and not to where the puck needs to be going.
Chris: I think we might be entering into a world where this needs to be a client server
Chris: model, where we have a back end server that runs headless, that has a directory
Chris: of sounds that we add to somehow either through a web front end or whatever.
Chris: And those sounds automatically get indexed, and then there's a front-end client
Chris: that either could be a desktop client or a web client, whatever,
Chris: that we can then connect to. Because production needs to be more nimble and
Chris: mobile these days, and you need to be able to move between machines.
Chris: I think a client-server model is something worth considering now.
Chris: The app that I have found to be the best, unfortunately, it's a Mac-only app,
Chris: is called Farragor, F-A-R-R-A-G-O.
Chris: and they have a lot of what you have in here in Bubbleworks, actually.
Chris: And so you have a really good start. You have a really good,
Chris: good, good head start here.
Chris: I don't know if it solves the problem of us needing to build our own because,
Chris: we also need things like, is it OSC or OCS, Wes?
Wes: OSC.
Chris: We need OSC support because when we fire off like a sound, we're firing it off
Chris: from a stream deck, which is going through bit focus, which is then triggering
Chris: it on a remote system through osc and,
Chris: you know so we need things so we can automate that because we've got um you
Chris: call them carts this this application calls them pages there's probably something
Chris: like 40 of them here something like that.
Wes: Yeah i'll have to think about the migration process too so some kind of api and.
Chris: Yeah yeah that'd be good too and so these stream deck buttons allow me to spread across 40 of those.
Wes: How many stream decks now?
Chris: Well, I have four stream decks sitting in front of me as we do the show.
Wes: And that's not enough.
Chris: It really isn't because I could.
Wes: Add— Takes you so long to cue the Rust clip.
Chris: Well, I just wasn't sure if I should be overusing it. I might be wearing that
Chris: button out at this point. I do have a few go-tos always ready, of course.
Brent: Do you have like a millionaire jingle ready?
Chris: I have a millionaire soundboard that is dedicated for that. So I have a button.
Chris: So that's one of the things, like I have buttons that take me to other boards too. Like, it's a lot.
Chris: And anything that could make that a little simpler, which is automation and
Chris: things like that, is a big part of it.
Wes: The other one we've been looking at is from listener whomever viz,
Wes: Leadstinger, which I believe does have OSC, which we have not fully investigated either.
Chris: Yeah, it's a whole project once we do.
Wes: But thank you, Alex.
Chris: That's really awesome.
Wes: And we love seeing listener made things like this.
Brent: I have a question here to add to Alex's curiosity. He says, what should it have
Brent: on Linux? And I'm wondering if any of the audio subsystems is something to consider.
Chris: Well, yeah, Pipewire. Yeah, it would be great if it could maybe support in different
Chris: output devices, right? Because one of the things that Fargo does that's kind
Chris: of nice is I can preview a clip on one sound card and fire the clip on a different sound card.
Chris: So I can check a clip while I'm live, double check that it's good for air,
Chris: and then when I actually trigger it, it then plays to the on-air sound card.
Chris: That's really nice. So I think really good Pipewire support.
Chris: And then an API, it needs to have an API,
Chris: Because it's going to get used as a server one way or another,
Chris: if it's not a front end or back end, but it needs to have an API.
Brent: We got a note here suggesting that we should take a look at the Mate Wayland desktop project.
Brent: So the question is,
Brent: is this something that is worth looking at? I mean, it's not a Mate official spin, let's call it.
Brent: But it's an independent project that is running 2604 Ubuntu.
Brent: So the LTS base, they're also using calamari's and the question is like,
Brent: should we try it? Is it interesting?
Brent: And maybe it's a little bit like some features that we would like to get out of it.
Wes: So I was wondering what was going to happen with Monte and sort of the X11.
Wes: Yeah, things have changed.
Brent: Right?
Wes: I guess it's using LabWC compositor.
Chris: I guess this could be interesting, too, from like Let Them Cook and then Mate
Chris: Official Upstream could maybe roll in whatever they figure out.
Chris: I'm going to take a different route. And I'm just putting this out there.
Chris: I wouldn't normally say this, but I think it might. I'm not sure if it's true,
Chris: but I think I'm feeling it right now.
Chris: And I'm wondering if the audience is feeling this at all.
Chris: I feel like 2026, the year of desktop hopping, stopped for me because 2026 became
Chris: the year where we all learned how to perfectly customize our preferred Linux desktop.
Chris: And now we have built workflows and we have fixed the things that bother us
Chris: or have solutions for them.
Chris: And so for some of us, like this is a settled topic in a way.
Chris: It has never been a settled topic in desktop Linux ever.
Chris: And I don't say this lightly because I think there's a lot of great projects
Chris: out there that deserve more users.
Chris: But are you guys feeling this? And is the audience feeling this? Is this just me?
Brent: I was feeling this the other day and I didn't share it with you guys because
Brent: I wasn't sure if it was like a permanent feeling or just some kind of fleeting.
Brent: But it's true. I haven't had the urge to like find the next greatest thing in,
Brent: at least six months, probably a year, like you say.
Chris: They've all gotten really good too. That is an element of it is they've just
Chris: gotten, Plasma's gotten really good, Gnome's gotten really good,
Chris: Hyperlint's gotten really good. Whatever your desktop is, they've gotten really good.
Wes: Yeah, I think I'm glad to see this. And it also seems like probably it would
Wes: enable like NixOS running Mate on Wayland down the road if this continues to be a thing.
Chris: It is definitely good to see this.
Wes: Yeah. Mate, I used to use for a while. I had installed it on some machines I
Wes: supported. It was never really for me.
Wes: You know, like there's a lot that I appreciated about what it did,
Wes: but it's not the interface style I want at the moment.
Chris: What about in a remote desktop host?
Wes: Yeah, that could be.
Chris: I think it's pretty strong.
Wes: It does fit in certain use cases pretty nicely. Yeah.
Chris: Yeah, I do think in remote desktop and low resources, office settings, perhaps.
Wes: And I didn't have any idea this existed. So I guess the project sent that in
Wes: to tell us about it, which is great.
Chris: Yes, thank you. Thank you. Well, Alexis sent us in a tip about a real battery health app.
Chris: It's the GNOME app that shows how much capacity your laptop battery has lost,
Chris: and how much charge it uses while asleep, which is two really good data points. Yeah.
Chris: So Battery Health Center also offers charge limits on supported laptops as well.
Wes: One amp instead of a pile of scripts. I like the style of this readme.
Chris: I'm trying to figure what is the – it is GPL3. Yeah, okay. Here's the UI.
Wes: I found it. Written in Rust.
Chris: I found it. Oh, geez. Okay. All right. All right. I like this.
Chris: It looks like a modern GTK application, but giving you the battery information you might want.
Chris: Well done. This is a great little find.
Wes: That's got a manual. That's nice.
Chris: GTK4, Libidwadia, 1.0, new recent Libidwadia. I don't know which version. Private by design.
Wes: Light and dark mode. And it follows your GNOME theme, so it fits in pretty first
Wes: class. Private by design.
Wes: Only a tiny little helper actually runs his route, so it's trying to be careful.
Wes: The whole thing doesn't need those kinds of permission.
Chris: Packaged for Ubuntu, Debian, and Debian derivatives, of course.
Chris: Fedora, it's in the Snap Store.
Chris: And you can build her from source.
Brent: Even has a tons of translations too which is i don't know it's impressing me
Brent: for like a little utility.
Chris: This is really nice because i was trying to do the math on do i replace a battery
Chris: do i just tough it out for a bit what am i losing overnight actually.
Wes: Seeing the data firsthand makes it a lot easier to.
Chris: Make that decision all right well do we have any from the feedback bench we
Chris: want to pull forward i think there was one or two in here.
Brent: We do have a couple little pieces of longer feedback here that i think are worth
Brent: bringing forward i'm gonna bring over nolan's,
Brent: nolan sent a note uh hey i'm nolan maintainer of spug i'd like to suggest it
Brent: for a home lab tools exploration spug is an,
Brent: agpl3 web dashboard you can self-host on linux of course uh one use case is
Brent: checking disk space on a few hosts from a browser.
Chris: Ah so you group.
Brent: The you can group the hosts run batch commands over their existing ssh connections
Brent: look at output per host you can also open individual web terminals and schedule recurring jobs so uh,
Brent: but the benefit is those managed hosts don't need to have or be a spug agent.
Chris: Yeah they just need ssh i guess huh.
Brent: I do like i think all boxes probably have ssh right.
Chris: It does also have a push assistant, though. So if you don't,
Chris: push assistant is a message push platform that integrates multiple channels
Chris: with telephone, SMS, email. OK.
Chris: Push.splug.cc.
Chris: People are just building like crazy.
Wes: It's so impressive. These days.
Chris: It really is. And, you know, I mean, you do often see Claude is in the top 10
Chris: contributors. But that's the way it is these days.
Chris: I guess the side effect is we're getting a lot of great free software really
Chris: quick. So, you know, you just have to live with that.
Chris: Claude's getting a lot of GitHub action these days. All right.
Chris: I want to pull one forward if I can. That was a good one, Brent. Thank you very much.
Chris: Why don't we go with this media system in a box too?
Chris: No signal AI. Oh, it's AI in a box. I think this is a commercial product.
Chris: But this is interesting that somebody is trying to appeal to the local AI crowd.
Chris: I don't know how much performance you're going to get out of this. But again, I think...
Chris: The actual signal I'm taking away from this is this is a thing people are starting
Chris: to try to productize and sell to average folks. It's a $30 USB stick that supposedly
Chris: gives you more AI at home. I don't exactly know how that works.
Brent: I did kind of a dive into this this morning because I got a little curious.
Chris: Yeah, it's a little strong on the promises, Brent.
Brent: Yeah, this is – so they call it no signal AI, which is basically you can imagine
Brent: a USB drive that has USB-A, USB-C.
Brent: The whole premise from what I can dig into is that it's kind of a prepper's tool.
Brent: So stored on the device is a whole bunch of like U.S. Army manuals,
Brent: FEMA stuff. There's National Weather Service publications.
Chris: There's also every. It's not just an AI thing.
Brent: Well, I think the idea is to have a bunch of like offline resources.
Brent: like um it has a copy of all the streets in the u.s for instance offline but
Brent: it also has uh first aid guides and things like that and you also included in
Brent: the package is an offline,
Brent: ai that you can use to go through the information and help you just find what
Brent: you need quicker or maybe,
Brent: more.
Chris: Okay I'm not buying that you could fit an AI model on a 20 ish 30 ish gigabyte
Chris: USB stick okay so it's alright here we go we got some details fast mode is the
Chris: default it uses Quinn 3.5 4 billion,
Chris: and smart mode uses Quinn 3.5.
Wes: 9 billion so I guess it would depend on what your system is and if your CPU
Wes: can chug through that yeah.
Chris: Yeah, I mean, you're not going to get this working great on an old ThinkPad during the apocalypse.
Wes: I like the idea, though.
Chris: Yeah, yeah.
Wes: In a few years, this could really be quite useful.
Chris: This is what I was thinking. I mean, it's kind of interesting now,
Chris: especially if you have decent hardware or a modern machine or laptop or video card.
Chris: But isn't it interesting that we're already here? That's the signal.
Wes: And this is something you want if you're doing this kind of prep.
Chris: I just think that part of it's really interesting. And so that's why I appreciated
Chris: the shout out from Niall.
Chris: We've got a bunch in here, really. We don't really have enough time to go through
Chris: all of these. Is there any last ones we wanted to kind of give a little shout out before we?
Wes: Well, we have one more kind of commercial product, but it's also a story. Okay.
Wes: Our business, Jeremy from Acronux writes in, our business is helping people
Wes: who find themselves up against corporate bullies to win their cases outside of a courtroom.
Wes: We're pretty good at it, not having lost a case in the last four years,
Wes: but we're heavy PDF users, and we've kind of exhausted the capabilities of a
Wes: lot of the flagship products of the major brands.
Wes: sometimes have to bring in secondary products to try and fill the gap.
Wes: Well, we also made a decision to shift from Windows to Linux.
Wes: That's where things get interesting.
Wes: I mean, a noble mission already, but assuming the same caliber of software was
Wes: available and quickly found out we were wrong. Our workflow capacity dropped by like 70%.
Wes: We had to cobble something together on the fly.
Chris: Oh boy.
Wes: But what we hadn't anticipated was the sheer plethora of development tools available
Wes: on Linux and our newest recruit in IT who said, I can build it.
Chris: Awesome. So instead of having to bail on Linux, they built it.
Wes: His first prototype was good. His second kind of sucked. And the third kicked butt.
Wes: We put some muscle behind the project with him leading the development and eventually
Wes: had software that did everything we needed it to do and more.
Wes: Acronux now takes care of all of our in-house PDF requirements,
Wes: exceeding the capabilities of the flagships we used to use.
Chris: Wow.
Wes: And we've decided to share. If we're building it for ourselves anyway,
Wes: why not let everyone else have it too?
Wes: We're offering it as a product. It's $200 for life, no subscriptions,
Wes: and covers four machines.
Wes: There's a seven-day trial up front with no credit card details taken.
Wes: We're not interested in making money because someone forgot to cancel.
Wes: If you see the benefit, you'll buy it anyway. And there's 24-7 support if you want that too.
Chris: I mean, definitely some businesses, they run on PDFs, docs, and Excel files.
Wes: And it's an offline application, right? So you can buy it, you can get it,
Wes: and then it's just yours in the way that software almost isn't at all anymore.
Chris: And it looks like, you know, if you're willing to give the email address and
Chris: the name, which you could just put Brent's information in there, you get a free trial.
Chris: First, you'd probably email Brenda, but you're going to get a bunch of download links.
Wes: Yeah, I've not given it a shot. I try to avoid PDFs as much as I can.
Wes: It'd be interesting to hear what people think, though. And are they interested
Wes: in this kind of stuff? Like, we do use some commercial software,
Wes: right? Like, Reaper is an example of that.
Wes: And we want to see that supports Linux. Yeah, absolutely.
Chris: And I love the idea of people switching to Linux now have the option to build
Chris: the apps they needed that prevented them from switching before. That's a big idea.
Wes: Especially if you are doing this much stuff. You probably do have some custom
Wes: workflows that you've developed and had to figure out with existing tools anyway. A lot of businesses do.
Brent: Well, we have even more picks for you, except these are boost picks.
Brent: And the first ones are baller boost picks.
Brent: Does that work, guys? Does that work?
Chris: I liked it. I liked it. Let's hit it.
Brent: Well, the dude is abiding again with 400,000 Satoshis.
Chris: With, I think it's a code here, gentlemen. It's hashtag clock, clock, clock dance.
Wes: Yeah. Hashtag 700, I guess, club.
Chris: Yeah, I like that.
Wes: But spelled an emoji.
Chris: I see, because the clocks are...
Wes: And the guys at the club dancing.
Brent: Oh, my goodness.
Chris: That's clever, the dude. Thank you very much.
Brent: Wes, does that break your filter, though?
Wes: Oh, don't worry. We're going to work it in. We're going to add support for that.
Chris: We'll work it in. When you're a baller booster, we'll make the time.
Wes: This was also a live boost of the live streams, and that's pretty great.
Chris: Oh, awesome. Coming in as the baller with the live stream. Thank you. Wow. I appreciate that.
Chris: I'll take the next one. NorCal Geek is back. Isn't that nice to see with 93,330 sats?
Wes: Oh, it's 95.
Chris: Oh, you're right. Did I say 95?
Wes: You said 93.
Chris: Oh, sorry. I'm sorry. 95,330 sats.
Chris: And it's a zip code boost to join the 700 club. Let's go, Brent.
Chris: Also, check out my inaugural holiday HomeLab submission.
Brent: Very nice, NorCal. There you go.
Chris: All right. Well, let's go take a look. Let's go take a look.
Chris: OpenSUSE micro OS HomeLab where Podman is queen. A Podman setup. Yes.
Brent: Sweet.
Chris: NorCal Geek writes, So HomeLab is a great learning experience to provide several
Chris: services to me and my family, from calendar to audiobooks to piehole and even an OpenClaw instance.
Wes: That's awesome.
Chris: Look at that HP Elite desk doing the heavy lift right there.
Chris: Is that a Blu-ray player? What is underneath that?
Brent: It doesn't look like a Blu-ray player.
Chris: Love that. I love the Piehole dashboard screenshot too. I wonder how many people
Chris: sent Piehole screenshot dashboards. All right.
Chris: Am I allowed to vote? I so far have not. I have abstained.
Wes: I think you can vote.
Chris: Can I vote?
Wes: Why not?
Chris: I'm going to give it a thumbs up right there. Boom. I just did it. Thumbs up.
Wes: Might as well test it.
Chris: Thumbs up deployed.
Wes: And 95330 is a zip code in Lathrop, California, San Joaquin County Sorry.
Brent: I missed that part How did you do that without your map?
Chris: Yeah, I didn't even hear the map I got.
Wes: The map out, I just kind of muted the mic a little You want me to rustle it around?
Chris: Can we confirm that zip code is a better deal?
Chris: Okay, thank you.
Wes: Kind of near Stockton, where I-5 meets State Route 120, population around 28,700.
Wes: Yeah, there's more details on the map now.
Chris: Wow.
Brent: Chris, I'm just looking at the bottom of this Home Lab submission.
Brent: I think you'll like this one. Why don't I read it to you? One more thing here.
Brent: My Open Claw agent is named Zora. Star Trek Discovery reference.
Brent: She is plugged into my calendar system, Mealy, and my Our Groceries Android app.
Brent: so she can help with meal planning, shopping, and reminding me of what's on the schedule.
Chris: The full loop. That's the full loop. You know, also, NorCal,
Chris: one of my favorite things to do is to name my computers after Star Trek AIs.
Chris: But all I got left now is the evil ones.
Wes: Yeah.
Chris: So that's Landru, you're coming up next. All right. Thank you very much.
Brent: I will also note that is exactly how you buy Chris's vote.
Chris: That's true. That is true.
Wes: And it worked.
Chris: Yep. Speaking of geeks.
Wes: Indeed, Outdoor Geek boosts in with 50,000 cents.
Chris: All right.
Wes: Hashtag 700 Club and can confirm transcripts in private feeds for launch,
Wes: bootleg, and live unplugged.
Wes: I'm using Antenapod. Transcripts, just follow the audio.
Chris: I don't want to spoil 2027, but I may be giving up the iPhone for 2027,
Chris: and I am in the market for a great podcast app.
Chris: Obviously, Fountain's on my shortlist. Antenapod's on my shortlist.
Chris: Podcast Guru is on my shortlist.
Chris: Am I missing any on my shortlists?
Chris: Should I try Pocket Cast again? I would like recommendations on that.
Wes: But now you just need to do a survey if you're going to be doing a survey.
Chris: I was doing a survey of IP camera apps last night.
Chris: Not that I am necessarily switching, but if I were switching to Android for
Chris: 2027, I would be looking for that.
Chris: Well, Cyberfighters here with a row of satchels, 11,101 Satoshis.
Chris: Hashtag 700 Club. you should take a look at this repo called FCK Data Brokers.
Chris: I see what got censored there.
Chris: It's a full Python script for automating data broker deletion requests.
Chris: It also offers a service to do it, but allows your clankers to do it for you. Hashtag 700 Club.
Chris: This is good. This is a good idea.
Chris: I remove people's data from data brokers. I like this. It's only one of my main
Chris: part-time jobs. Wes, this is fun. Have you seen this?
Wes: Yeah. 100% Python. No dependencies. It's free, runs on your computer,
Wes: all the details stay local, and tries to make data brokers delete you.
Chris: Brent, I think you should test this for us.
Brent: Yeah, I was always kind of interested in those services that you've seen in
Brent: various places, suggesting they'll help you be more private, et cetera.
Brent: And I was always like, ooh, that's interesting, but I also don't trust you because
Brent: now you have my information. I don't trust you storing the information.
Brent: So, but if we can do it ourselves,
Brent: Because that's basically what they were offering was to just do all the hard work for you.
Brent: This is very, very attractive. So I'm going to, I think I'll leave this one open in a tab.
Chris: There you go.
Wes: Listen to what it does. Gets the list of registered data brokers, all 600 and more.
Wes: Writes each one a real legal deletion and opt-out letter in your name,
Wes: quoting the law where you live.
Chris: Wow.
Wes: Can send the letter if you hook it up with a mailbox or hand it to you ready
Wes: to send. It'll also check what they wrote back and tells you which excuse it
Wes: is and what to answer. and then chases the ones that go quiet and tells you
Wes: where to file a complaint about the ones that refuse.
Chris: So it sounds like I need to have a snail mail platform that I could hook this
Chris: thing into that could both send mail and ingest physical mail and then it could
Chris: evaluate and it could do the loop entirely on its own.
Wes: Yeah.
Chris: Well, that's a reasonable thing to do, I think. Instead of spending that time
Chris: calling the data brokers myself.
Wes: It knows the settings for Gmail, Outlook, Yahoo, and iCloud.
Chris: Oh, so it'll do email too.
Wes: And you can give it an app password and then away it goes.
Chris: Cyberfighter thank you very much that's also very apropos for today's episode
Chris: indeed friendly would you like to take fuzzy.
Brent: Uh yes as soon as i can find it uh sorry um the doc.
Chris: Is absurdly large it is a big.
Brent: Show it is and i was still reading all about that app that's great fuzzy missborn did boost in 7777 sats,
Brent: I think it's that number because hashtag 700 club. Here's some funds for that
Brent: Brent's, for Brent to join you live at the studio.
Chris: That Brent.
Wes: Awesome.
Chris: Thank you, miss. Appreciate that. Thank you. It's going to be a good 700.
Chris: Pabby's here with 7,108 Satoshis.
Chris: Boosty, boosty, boost, boost. All right. I'll break it out for you. I'll break it out.
Wes: I don't more of those fresh samples.
Chris: I keep it. There you go. I keep it privately on a separate tab for only special requests.
Wes: We got the reverse one, right?
Chris: If somebody were to request it, perhaps for...
Wes: But maybe they've forgotten that it exists.
Chris: Sure, sure, sure. Well, Magnolia Mayhem probably deserves it. Here we go.
Chris: 2,100 sets. Just playing around with this web boost thing. Hashtag 700.
Wes: Well, thanks for trying it. It does seem to have worked.
Chris: Thank you both. Appreciate you very much.
Wes: Dash Dummy comes in with 11,109 sets.
Wes: Good finds, Chris. I've had the Echo Show 5 Gen 1 and the Echo Dot Gen 2 sitting
Wes: in the drawer just waiting for this to eventually be possible.
Chris: Awesome.
Wes: After listening to the episode, my project Echo Freedom has kicked off and the
Wes: show is now running Tech 05 and away from Uncle Jeffrey's sticky mitts.
Wes: Hashtag 700 Club.
Chris: Very well done. This, I'm not kidding you, is kind of the hit device in the family.
Brent: Really?
Chris: The wife went off and got one on eBay so we can set one up for her in the kitchen.
Brent: What?
Chris: And my daughter saw the one I set up for Dylan in his room. She's like,
Chris: well, I want one. Yeah. They love it.
Brent: You've been trying devices on them for literally decades, I think. And this is the one? Why?
Chris: Well, it's the combination because it's an alarm clock and it controls all the
Chris: smart stuff that they now have.
Chris: And I think the real, real cincher is if you have cameras set up in Home Assistant
Chris: and you pair this thing with Home Assistant, one of the swipes automatically lists all the cameras.
Chris: And now they can just pull up chicken cameras whenever they want and they can
Chris: watch the chickens on their little show.
Chris: So they have their little show sitting there with the chicken going now.
Chris: So now I've got to get more somehow.
Wes: I mean, it feels so much closer to like if you were a guest on the Enterprise
Wes: and you just had like a little terminal you could pull up and explore.
Wes: Like, what does this house, this system offer?
Chris: It helps that it's Elkhart's themed. It does help that. There it does. Yeah.
Chris: This next one.
Brent: Magnolia mayhem is here with 5,000 cents.
Wes: Magnolier?
Chris: Magnolier, yeah.
Brent: I worry for podcasting. The likes of YouTube and Twitch feel like a supermassive
Brent: black hole, drawing in any new media creators who decide to start publishing there.
Brent: There's a handful of points of resistance that maintain the way things should
Brent: be, and JB is one of them. Thank you for that.
Chris: Boy, I agree with this one. I tell you what.
Wes: Well said.
Chris: So not only is it the YouTube problem, but then everybody's going to be able
Chris: to, you know, pretty much skip ads.
Chris: It's going to be rough out there. For anybody that doesn't have a value for
Chris: value model, it's going to be bad.
Chris: Yeah. But you know what? We have time and people can make changes.
Chris: So perhaps something will change.
Wes: Thank you, Magnolia. RSS is still great.
Chris: Thank goodness for RSS, right? Hoo-wee. Well, BG2600 sends us our first row
Chris: of ducks for the episode.
Chris: Discord TUI client recommendations. Ah, here we go. Concord is what I personally
Chris: use fast, zero issues, and it is written in Rust. Oh, man. Oh, man.
Chris: Rust is just out of control. Install with cargo, homebrew, or Nix.
Chris: Also, thank you for showing me Nebula. I use Tailscale daily,
Chris: but I added it to my home lab network last week as redundancy in case Tailnet goes.
Chris: Hashtag 700 Club. Very well done. Thank you very much, BG.
Wes: Yeah, let us know how that goes.
Chris: I'll take a look at Concord, and I'm glad you're trying out Nebula. Look at that. All right.
Wes: Rolling right into the Fiat boost. We got $400 from Eric the Magician.
Brent: What? Wow.
Chris: Eric did.
Wes: I've been having a not so great year, but I look forward to listening to the show when I can.
Wes: I've learned a lot over the years and hope to continue learning in the years
Wes: to come. Hashtag 700 Club.
Chris: Well, thank you, Eric. Glad we could be there when you can.
Wes: And wishing a good 2027 for you.
Chris: Indeed, indeed.
Wes: Thank you for the support.
Chris: All right, are you boys ready for another one? Brace yourselves,
Chris: because that wasn't our only Boller Boost.
Chris: Sheckles here, also live, with 400 Pia Dutta!
Brent: What?
Chris: Coming back into the Linux world after a few years. Wow, what an entrance.
Chris: And it's been an absolute treat listening to you friendly folks once again.
Chris: Thank you. Safe travels, Brent, and hashtag 700.
Wes: Well, nice to have you back.
Chris: Thank you, Shaq. It's good to hear from you. And thanks for watching live, too.
Brent: I'll take this one. Chess Mango is here with 100 fiat dollars.
Chris: All right.
Brent: Brenty, Brenty, Brent, Brent, Brent. 700 Club hashtag.
Chris: Excuse me. Do it again. Do it again. It just surprised me.
Chris: I didn't read it. I didn't read it ahead of time.
Brent: Brenty, Brenty, Brent, Brent, Brent. Hashtag 700 Club.
Wes: Couldn't agree more.
Chris: Absolutely profound, wise words. Thank you, Chess Mango. Appreciate you.
Chris: That got me. Adversaries is here with $100. All right.
Chris: brentley won't pin his tabs maybe this will help hashtag.
Brent: 700 club amen to that brother if anything can.
Chris: You get out yeah there we go,
Chris: we'll have to do a tab on it when he arrives.
Brent: Good point.
Wes: I mean that's required to get on the studio wi-fi.
Brent: Thank you you know i rebooted my computer today because I was trying one of
Brent: our picks and I only had like five windows open and I thought something went wrong. But it turns out.
Wes: They don't all restore.
Chris: But the five have a thousand tabs so everything was okay.
Brent: Yep, yep.
Chris: Yeah, yeah.
Brent: All totally good.
Chris: Funny how that works. Funny how that works.
Wes: Well, Tracy comes in with another $100.
Chris: Oh, are you serious?
Wes: I am.
Wes: You guys make me learn, think, and laugh. I don't put up with that kind of crap
Wes: from just anyone. Love the show.
Chris: Very good, Tracy. Thank you.
Wes: Thank you for the support and the listening.
Chris: That's great. Thank you very much. Hashtag 700 Club to you because I'm putting it in there.
Chris: I'm adding. I'm tossing it in. Gene Bean's here with $50 in fiat.
Chris: Bring Brent to the 700 Club. Woo, woo, woo, woo.
Chris: Nice. Thank you, Gene.
Brent: You guys are amazing. But Crash Master is also here with $50.
Chris: All right.
Brent: Hashtag GoBrentGo, hashtag 700 Club.
Chris: Very good, Crash Master. Thank you very much.
Wes: Tetra Pulse comes in with $50.
Wes: This was going to be an ICBM, that is an intracontinental Brent mover,
Wes: But I found he was fully funded. Have a general boost anyway.
Chris: Isn't that good news? You can keep doing Hashtag 700 Club if you want because
Chris: I realized we also have to send him back.
Brent: Oh, yeah.
Wes: We can't keep him forever.
Chris: Intra-continental Brent mover is good. That should be our planning group when
Chris: we're talking about how to get Brent here.
Chris: I'm going to say Mogathen. Mogathen comes in with $35 fiat.
Chris: hashtag 700 club thank you Mog appreciate you.
Brent: Well Stewie is here with 25 fiat alright,
Brent: uh LFG boys you guys gotta translate this one for me LFG here's to 700 more.
Chris: Let's fun go oh right right right thank you Stewie appreciate you Anonymous
Chris: here with 25 dollars hashtag 700 club very nice.
Wes: A dash dummy came in with 25 bucks.
Chris: As a random one.
Wes: Saw you only had 23 for the goal so here you go hashtag 700 club well thank you.
Chris: Thank you thank you very much.
Brent: Well self host undertow is here with 25 fiat,
Brent: Make like a moose and trample hashtag 700 club.
Wes: Oh, he will.
Chris: Yes, indeed.
Brent: The moose is on the move.
Chris: Unicorn 1999 is here with $10. Happy 700 club. Enjoy the distro talk.
Chris: Keep talking about Ubuntu, Fedora, and Nix as they come out with new things.
Chris: Thanks for all the shows.
Wes: Nice feedback. We can do that.
Chris: Thank you very much.
Wes: Uh, lamb curry, boosin, $7.43.
Wes: Brent to studio make it so hashtag 700 club.
Chris: Okay Groovy was here with $7.42 as well boom 700 club thank you very much.
Wes: Alright that brings us to the free member boost section of the boost alright
Wes: starting up with member Jimmy now I don't want to crap all over your flagship
Wes: but this show sucks compared to old Coda radio,
Wes: conspiracy theories assassination plots complaining about the IT profession.
Wes: Absolute top shelf work. Can't wait. Mom and dad are getting back together. Woo!
Chris: That is true. I am rejoining Michael on the Coder Radio program every other
Chris: week at Coder.show. So tomorrow we're going to record some holiday episodes
Chris: that will be coming up in your feed over there at the Coder.show.
Wes: We also got there, hi PJ, great review.
Chris: Ah, yes, wasn't that great?
Wes: It was.
Chris: Canes now comes in with a number of those. Oh, thank you, pronounced Canes out.
Chris: I wanted to give another plus one for more clinker therapy. Not that you have
Chris: time for a regular podcast, but I wouldn't mind at least a bootleg feed.
Chris: I finally took time to get a Hermes and open code on my 4090.
Chris: Man, is it a game changer. I'm getting some work done.
Wes: That's exciting. You'll have to let us know what you get done.
Chris: Yeah. Tell us about it. I love local AI stories. So tell us.
Brent: Mike from Kentucky is here with a free members boost. Glad to hear you're back
Brent: with Mike on the Coda Radio Show. Still miss self-hosted, though, with Alex.
Brent: Any chance you can get him back for something like a monthly self-hosted chat?
Chris: You know, Alex, I think, is moving tomorrow. It's just very soon.
Wes: Sometime within the last couple of days.
Chris: I think. Yeah, so he's going to be a busy guy, but we keep tabs.
Chris: And when he's, you know, settled and feeling bored or has some time,
Chris: I think we can do just such a thing.
Wes: Got the, you know, whole new studio set up and all that.
Chris: Yeah, well, he's got the studio set up, right? That's the bar.
Wes: I assume that's the very first thing you do.
Chris: I would imagine.
Wes: Not any of that, what the family needs or anything.
Chris: You get the studio bill. You do the studio. You get the server set up.
Wes: Yeah.
Chris: Then you get everything else going. Yeah, yeah. Nemo here, I think that's how
Chris: you say it. I love it, is also a fellow Elcars fan and a member.
Wes: Good taste.
Chris: I made an animated theme for Token TV, which displays AI usage on a tiny Wi-Fi
Chris: clock. I call it Token TV.
Chris: He's also got a Nix Flake for it. What's up, boys? My Homelab submission is
Chris: also in, although I think he might have got his link cut off.
Wes: Okay, but good. Thank you for submitting.
Chris: This is so great. It's basically like, you know, how much token he has left
Chris: on his plans on a little heads-up display.
Wes: Turn a $5 AliExpress clock into pixel pets for cloud code and codecs.
Wes: They react to your agents and keep your usage limits in sight. No firmware flashing.
Chris: Can we just take a moment and appreciate how L-Cars is holding up across different
Chris: form factors this many years later after he could have created it?
Wes: It's finally the right time for it now. We're ready.
Chris: Yes.
Wes: Eric, the magician member boosts in. Well, actually, you should read it, Chris.
Chris: Okay, well, Noah's Portal, I couldn't find it on Google until you,
Chris: me, mentioned they are behind Hermes.
Chris: Is that how you actually pronounce it? I kept reading it with a French accent.
Chris: Anyway, hi, team, catching up on the backlog. Great.
Wes: So I checked because I saw this boost come in, and I guess it's noose.
Wes: That's what they say on their website.
Chris: Ah, noose portal, N-O-U-S.
Wes: Like the word N-O-O-S-E.
Chris: Like a noose around your neck. What a great association. I love that. Not.
Chris: But I do love her maze, and I do think the news portal doesn't get enough attention. It's not.
Chris: Like it's an open router killer. It has way less models, but it's pretty reasonable
Chris: pricing. And right now, or at least they have for the last few weeks,
Chris: they had 80% off DeepSeek 4, which is just already so cheap.
Chris: And then a couple other things they do is they will let you pass through a ChatGPT
Chris: subscription. They also give you a free web search route, I believe,
Chris: which can be kind of nice.
Wes: And you support Hermes.
Chris: Yeah. And you can do like a single sign-in to your Hermes agent to that,
Chris: and they get access to all those models and everything.
Brent: Anonymous is here with a free members boost. Thanks for talking about the Echo
Brent: Show 5 uses. Muse managed to find me a second gen on Facebook Marketplace for only $25.
Chris: The face bag. I should have looked on the face bag. Oh, what?
Chris: People are charging an arm and a leg on eBay.
Brent: Picked it up this morning and searching for more for setting up with my kids
Brent: over that Christmas break.
Chris: They will like it. I didn't think. I was like, here, Dylan, I made this for you.
Chris: If I would have known he would have liked it this much, I would have saved it for Christmas.
Brent: Honestly.
Chris: Had I known.
Brent: Take it back. Take it back.
Chris: Yeah. Yeah. You know that? You know that thing I already set up for you?
Brent: That's a gift.
Wes: Turns out. Early Christmas.
Chris: Merry frigging Christmas. So, yeah, good job, Anonymous. Let us know how it goes, please.
Chris: Gene Bean's here with a free member boost. Have you seen Backwind TV?
Chris: One person runs it, according to backwind.stream slash donate at least,
Chris: that sites is cartoons, soap operas, home shows, news, classic TVs,
Chris: movies, old commercials, and more.
Chris: Always on, mid-show, free, with no account.
Chris: Is this like one of these archive.org frontends?
Wes: Yeah, so there's a few of these, right? So like we actually played something
Wes: kind of similar, Attention Choppers, in the live stream today.
Chris: Attentionchoppers.net. Go check that out. You will thank us.
Wes: But then there's also Spelunker, K-R at the end there, Spelunker.tv.
Wes: And there's a bunch of these kind of indexes and things that will use the Internet
Wes: Archive or other sources. I think back one has some Pluto in here too.
Chris: This one's a weather channel. It has today's local forecast channel.
Chris: All right.
Brent: For where?
Chris: For your local location, I imagine.
Brent: Oh, okay, okay.
Chris: You just got to use browser location.
Wes: There's a few other ones. Telebox is a British one, I guess.
Wes: Yeah, and part of the clever innovation is you can kind of, the actual page
Wes: can, or the server can put together the schedules and all that,
Wes: but they don't have to host the video.
Wes: That ends up getting plumbed right from the Internet Archive,
Wes: which is another reason the Internet Archive is so amazing.
Chris: How does it have Disney cartoons on it? How is that a thing?
Chris: Wow, this is some really good stuff. This is actually better than your average.
Chris: Okay, they've got like a news feed on here. That's cool.
Wes: And there is like a tip jar. Part of that goes to the Internet Archive. So that's nice.
Chris: Oh, they have a holiday channel. Oh, that was Bigfoot in BC.
Brent: Oh, no. Sorry.
Chris: That's like one of the old stop motion Christmas movies they have on here on the Holiday Channel.
Chris: Or maybe it's not stop motion, but it looked like the deer was.
Chris: They've got Scooby-Doo on the Cartoon Planet Channel. This is really good stuff.
Brent: How is this allowed?
Chris: SpongeBob and Fairly Oddparents. Those are current.
Chris: There's some current stuff on here, too. All right. Anyways,
Chris: so that is backwindtv.com if you want to check that out. Thanks, Gene. That was fun.
Chris: let's round it out with Trey and self-host undertow Trey writes you guys make
Chris: me think learn and laugh I don't want you to know I put up with that oh Trey
Chris: came as a member too I love it Trey thank you very much.
Wes: Yeah I guess we got two from self-host undertow as well here's my plug for putting support
Wes: on autopilot I told myself years ago that my first boost would be a proper self-host
Wes: an LB hub boost and well I'm still on the journey that's fair bumped up to signal
Wes: now since I get far more value than any other sub I pay for oh thank you very much Oh.
Brent: Wow.
Chris: We do try. We try to make the bootleg worth it.
Chris: Clock in right now, two hours and 26 minutes for the bootleg version.
Chris: So if you've got to commute, the bootleg could be worth it.
Chris: All right, boys, let's round this up and get out of here because I think this
Chris: is one of our best ever, and it really helped put us over the line to actually
Chris: get Brent here, and it's a great way to send off the last episode of the year
Chris: that will have live boosts.
Chris: I think we may have boosties next week, but I don't know. We may not have –
Chris: I don't know exactly how it's working because it's the end of the year episodes.
Wes: We invent it as we do it.
Chris: Yeah, we're kind of making it up this year. It's going to be fun.
Chris: It's going to be new. So this was really your last chance to definitely get it in this year.
Chris: Well, maybe one more week. I'm not sure, but I'm just so blown away.
Chris: So let's just run through this really quick, okay? So I want to thank everybody who streamed us.
Chris: We had 35 people stream. And, oh, I know, I'm sorry, 16 people.
Chris: The numbers are around anywhere. But it doesn't matter because just the final number is what matters.
Chris: This is really important. This is an amazing moment in the show right now.
Chris: This episode, episode 696, right before episode 700, stacked 3,647,841 situation.
Wes: What the heck?
Chris: That is absolutely unbelievable. Thank you, everyone.
Chris: You know, this has been a crazy rough year, so talk about ending on a high note.
Chris: We really do appreciate it, and we're going to be bringing our Brantley out here for episode 700.
Brent: I want to bring out something. Do you see, so Wes, you created like little totals
Brent: for our hashtag 700 club, and it turns out the fiat is 1, 2, 3, 4, 8, 5 in total.
Brent: Isn't that funny? I think that deserves a sound clip.
Wes: Distributed collusion? I don't know how they're doing it.
Chris: I don't know what that is.
Chris: But it's electric. I know that. I know that. Do you think it's a Spaceballs
Chris: boost message maybe? I do.
Brent: I think they're colluding for Spaceballs.
Chris: It could be. Weird. There you go.
Chris: Wow. Thank you, everybody. Really do appreciate that. And thank you to our members
Chris: who put their support on Autopilot. Don't forget you to get that free member boost.
Chris: And we lax that a lot. Now, we did a whole picks episode, so I don't have a
Chris: pick segment for you right now because that's what the whole show is about.
Chris: So I'll just end with a little bit here. The launch is going to be live on Tuesday.
Chris: if you want to catch a Tuesday show that's actually on Tuesday.
Chris: And then we're back on Sunday, December 13th at 10 a.m. Pacific,
Chris: 1 p.m. Eastern with the Holiday Home Lab.
Wes: Got a couple of days left if you want to get your submission in,
Wes: but not too many because we've got to start reviewing them.
Chris: And you can help us with a vote, too. If you go over there, go view the gallery,
Chris: help us with a vote. It makes our job a little easier, gives us the signal.
Wes: And join us live to check them out if you can.
Chris: Yeah. It's our last live episode of the year. And also, we did the voting thing
Chris: on your recommendation, and it has been so much fun.
Chris: You guys were absolutely right. You said that's the one way we could make the
Chris: Holiday Home Lab better. That was the number one feedback item we got.
Chris: And you guys nailed it. It's made this a lot more fun for us,
Chris: too. So one more plug, holiday.jupiterbroadcasting.com for that.
Chris: And, of course, we'd love your support at boost.jupiterbroadcasting.com.
Chris: This is sort of a unique thing as we were past the 13-year mark and we reached the 700 episodes.
Chris: there's very few things that are focused on Linux that have lasted this long. Maybe...
Chris: Very few, as I think about it. So you guys have been absolutely vital in 2026,
Chris: in making that possible.
Chris: It's been progressively. You've been stepping up more and more over the years.
Chris: And we did a lot of the lift the first few years, but you guys have carried
Chris: it this year. And so I just want to say thank you again.
Chris: Really, this is one of those episodes that really does set the bar,
Chris: and we really appreciate it.
Chris: Wes, is there anything we could leave them with? A little extra maybe if they
Chris: want more show deets or metadata, things like that?
Wes: Yeah, well, these days, actually, you can find transcripts on our website and
Wes: in our RSS feed. So it's in the app that you use or if you want to do it on the web.
Chris: So good. Thank you again.
Wes: Yeah, CG crushing it. Also, the website has some pretty baller search now,
Wes: too. So if you're trying to find something, check it out there.
Chris: Oh, yeah. We haven't mentioned enough that the search has been substantially
Chris: upgraded on the website over to biterbroadcasting.com.
Chris: But now the combination of the transcripts in there, it's so good.
Chris: there's also an MP4 in that RSS feed that's linked up. If you want to go grab
Chris: that and then just put that in your, you know, TV or whatever,
Chris: however you watch your MP4s, you could do that as well.
Chris: And of course, like Wes said, join us for the holiday home lab live next week.
Chris: And like I said, 10 a.m. Pacific, 1 p.m. Eastern, you go to jupiterbroadcasting.com
Chris: slash calendar and just add that to your calendar now.
Chris: So that way you don't forget it. Cause it's going to be a heck of a banger and
Chris: we'd love it. If you joined us.
Wes: Also, the live notification on the website's working again. So if you're on
Wes: the website, you can see it's live, slash live, jblive.tv.
Chris: And if you've got a podcasting 2.0 app, you also get notified if we're live.
Chris: It's happening, boys. It's happening.
Wes: Your excuses are going down, audience.
Chris: That's right. Thank you so much for joining us on this week's episode of Your Unplugged Program.
Chris: We appreciate you. Thank you also for sharing the word about the program.
Chris: And you know, we'll see you right back here next Tuesday, as in Sunday.
