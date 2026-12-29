---
title: "699: Five Long Years (Transcript)"
podcast: "LINUX Unplugged"
date: 2026-12-27
method: rss-transcript
---

Chris: Hello, friends, and welcome back to your weekly Linux doc show. My name is Chris.
Wes: My name is Wes.
Brent: And my name is Brent.
Chris: Hello, gentlemen. Well, coming up this week, as we round the corner at episode
Chris: 700, we're looking back at some of our favorite moments on the show.
Chris: Then we'll round it out with your boosts and a lot more.
Chris: So before we get to that, we don't have a mumble room, but I do want to say
Chris: good morning to our friends over at Define.net.
Chris: Check out Manage Nebula from Define Networking. We give it a big recommendation.
Chris: It's a decentralized VPN built
Chris: on the open-source Nebula platform that we love right there, full stop.
Chris: It starts with an open-source product that you can check, monitor yourself.
Chris: There's no single VPN server to knock over as well with Nebula. I love this.
Chris: Your hosts find each other through the lighthouses.
Chris: You can host those nodes yourself, or you can use managed Nebula from defined
Chris: networking and help augment it. You've got a lot of options and flexibility.
Chris: You can migrate between them and back and forth as you like.
Chris: You can control the keys. It really is great.
Chris: It has been and will be one of my go-to networking tools now,
Chris: and you can get started, 100 hosts, 100 of them, no credit card required,
Chris: at define.net slash unplugged.
Chris: Head on over there, define.net slash unplugged.
Chris: Well, I'll just give it a quick mention. We'd love to see it at LinuxFest Northwest.
Chris: I think it'll probably be a little bit before we start regularly plugging it
Chris: again. So one last mention for a bit.
Wes: If you're doing the planning for the new year, get it in now.
Chris: What do they got to get in, Wes?
Wes: Well, you can still get in to speak if you'd like. January 15th is coming up fast.
Chris: It's coming up fast. You got a little bit of time, though. But I don't know.
Chris: We maybe give it one more plug. But then, you know, it's going to be too late. So we wanted to.
Wes: Maybe try and get some good rates early on a hotel room. Maybe book your step plan.
Chris: Why not? Why not? Come see your buddies. I'm sure Brent's already got it penciled
Chris: off on the calendar and everything's straight away.
Wes: Better.
Brent: Remind me to find my new planner.
Chris: Because it's clearly not a surprise since we've been mentioning it and he knows it's coming.
Wes: April 23rd through the 25th.
Chris: There you go.
Wes: You know, 2027 at the Bellingham Technical College in Bellingham, Washington.
Chris: One of two things will be possible, as we all know. It's either going to be
Chris: gorgeous and it'll be showcase of the Pacific Northwest in early spring.
Chris: Or it's going to be a dumper and it's going to rain like crazy.
Wes: But the only way to find out is to go.
Chris: And the funny thing is, one of the best years we had recently,
Chris: it was a dumper. It rained like crazy and we had a great time.
Chris: People still, we still ate outside and all of it. We just, you know what?
Chris: People were just total animals. It's a great experience and like Wes has said
Chris: before, it's also a great place to speak.
Chris: They're also looking for volunteers, all of that. Linux Fest, northwest.org.
Chris: The new year, new events. You know what I mean? All right, with that,
Chris: let's get some of our favorite moments.
Chris: Ladies and gentlemen, the first annual Linux Unplugged Tuxies.
Chris: Our audience voted on the best open source newcomers, projects of the year, text editors, and more.
Chris: And it's our chance, after a real ball buster of a year, to say thank you.
Chris: So we'll start with, why don't we start with the best text editor?
Chris: Because I think that's a good place to start.
Wes: Get the divisive one right out of the way. Yeah, we just got a deathy elephant in the room.
Chris: And this is the one I think maybe we even want to contest right off the beginning,
Chris: but with 53 entries out of 208 answers for this category, 25%,
Chris: thus the winner, went to Vim. Vim.
Chris: And there was a couple of runner-ups in this category. VS Code came in at number
Chris: two. Emacs at number three.
Chris: Brent, do you have any objections to giving the win for the best text editor of the year to ViVim?
Brent: I mean, only that I don't know how to get out of it. But other than that,
Brent: I think we should go for it.
Clips: You'll find out in 2023. All right. So our best text editor of the year is Vi
Chris: or Vim, which leaves VS Code up for voting next year.
Chris: And I think it's nice. It's nice to see a classic win one, right?
Chris: And we had a tie at number one for Vim and VS Codeium.
Chris: And you guys remember what we had to do here? Make a hard decision. We did.
Chris: We decided that Vim had won enough times and that it was time to Hall of Fame Vim for one year.
Chris: Now, this is kind of tricky. We're doing this right off the top.
Chris: But what this means is that Vim is in the Hall of Fame. It's already kind of an automatic winner.
Chris: And so it is not actually a candidate for this year. But we wanted to still get the metrics.
Chris: Our end results have a bit of a shakeup as a result of this.
Chris: Kate, still the number three.
Chris: Nano, still the number two.
Chris: It's incredible. It's so good. But coming in now at the number one spot with
Chris: 30% of the boats, you ready for this?
Chris: VS Code.
Chris: The number one text editor for 2023. All right.
Chris: VS Code's been nipping at Vim. I think if Vim could have been a candidate,
Chris: it would have narrowly beat out VS Code.
Chris: Can you believe Microsoft now, after just a couple of years,
Chris: has managed to reach the top of our list over and over again,
Chris: and this year becomes the winner?
Wes: I mean, it feels appropriate to me because as I was preparing the cramwork behind
Wes: the boosties, I was doing it in VS Code.
Wes: That did not influence the results i love it,
Chris: yeah of course not no no but it is how the audience voted uh we included for
Chris: those of you wondering yes we included vs codium in this count as well so it's
Chris: vs code proper and vs codium freedom edition freedom eagle edition uh coming in number one,
Chris: we have some new entrance into
Chris: the 2024 category for the best text editor and a little bit of a shakeup,
Chris: so for 2024 the number four voted top editor by our community was helix number
Chris: three kate and vi and vim and nano came in three-way tie at a three-way tie,
Chris: neo vim came in at number two with 15 of the vote just slightly edging out those
Chris: other three yeah and with 25 of the vote vs code is the best text editor of the year,
Chris: Again, two years in a row, VS Code. Zed didn't even make the list.
Clips: I just was double checking that. Yeah, and that's why I kind of included number
Wes: four here, just to be like, look, it wasn't, you know.
Wes: Yeah. It wasn't about to make the top three. People need to be Zed aware.
Chris: Well, this week, Pop! OS 24.04 LTS with Cosmic Desktop 1.0 shipped.
Chris: It's here. It's available right now. It's real.
Chris: And Carl, the CEO of System76, joins us right now to talk about it.
Chris: Carl, welcome back to the show. Last time we came to visit you,
Chris: this time you're coming to visit us, and it's a big day, sir.
Chris: Congratulations on the new release.
Carl: Oh, thank you very much, and thank you for having me on the show.
Carl: It's always a pleasure with you guys.
Chris: Okay, so let's tell everybody what's happened. This week, Pop!
Chris: OS 24.04 LTS shipped with Cosmic Desktop, and is this considered Cosmic 1.0
Chris: or Cosmic Stable now? It is.
Carl: We reached 1.0 after about three and a half years of work and a lot of design
Carl: work that came even before that. So, yeah, it's a major milestone.
Carl: I can't tell you the endurance it takes to build something over three years
Carl: and then finally get there.
Carl: It's actually a little exhausting, but it's really exciting, too. Oh, I bet.
Chris: Would you do it again? Absolutely. Oh, you would? Yeah.
Carl: Okay. You know, it took us longer to build Cosmic than it took to build a factory. Yeah. Wow.
Chris: Has it been three years, five years, three years? How long has it been?
Carl: Yeah, it was about three and a half years of development time,
Carl: development and design time.
Carl: I think the factory was up and running really in about 18 months.
Carl: Oh, man. Now, that was, you know, first shot factory, but that's not actually
Carl: that different than first shot, you know, desktop environment release.
Carl: Like, you know, we didn't have all the machinery that we wanted.
Carl: We didn't have all the capabilities we wanted, and those grew over time.
Carl: But still, just to get to the point where we're doing the things we need to
Carl: do to ship hardware, to get all the things we need to do to ship Cosmic, took twice the time.
Chris: I bet you probably got more pushback over launching a desktop environment than
Chris: you did trying to manufacture in the States, too.
Carl: You know, not really. No? Yeah, I think...
Carl: I don't know.
Carl: If we just didn't see it, but from my perspective, people were really encouraging.
Chris: I mean, yes, but it also seemed like a crazy endeavor, to be honest.
Chris: I mean, like, who has time to build computers and laptops and support all of
Chris: that and also create a desktop environment? It just seemed super ambitious.
Carl: It is, yeah. It's ambitious.
Carl: But I think that you run up against some kind of limitation,
Carl: and you can either choose just to ignore it and keep doing what you're doing,
Carl: or you take the dive and do something totally new and ambitious and kind of crazy.
Carl: And that is definitely our MO.
Wes: I mean, you don't build U.S. factories either. i think um the the history with
Wes: pop i mean from you know cosmic sort of starting as customizations on top of
Wes: gnome setup and the years now that you've spent shipping you know,
Wes: a different i would say improved version from this ubuntu base i think that
Wes: built credibility that showed like oh you guys really can do your own thing
Wes: and it it has been worth doing and i think that,
Wes: maybe bought some trust and willingness to to wait for cosmic in the community
Carl: yeah it's a good point once you've,
Carl: Like, bitten off smaller pieces and showing what you can do.
Carl: And then you, yeah, you gain that trust over time. I'm almost the opposite.
Carl: I give 100% trust, and then I don't like him, like, get shaved away over time.
Carl: But I understand that, especially when, you know, this is something,
Carl: I think, you know, we proved what we could do in enabling hardware that wasn't
Carl: there before. That was part of what we were doing with Pop!OS.
Carl: And then when we started, we always listen to our customers and what they're doing.
Carl: And so when we came up against things that we really wanted to do because we
Carl: knew they were asking for it, we just worked on a new type of user experience
Carl: inside of Pop! OS on top of GNOME, with GNOME extensions. That worked really well.
Carl: But our ability to continue to push the envelope, do the things that we were
Carl: hoping to do, and do it in a frictionless way was becoming limited.
Carl: And now the world's always true. We could do anything.
Carl: It was a lot of work getting to the point where a customer can go from PopOS
Carl: 2204 with GNOME that had been around for a very long time to a completely brand new desktop.
Carl: And we felt like you could do that without feeling like you lost things and
Carl: you actually feel like you gained things.
Carl: Now, there are some things that are there that, you know, gaps we didn't fill.
Carl: I think our Wacom tablet experience isn't great, and that's something we're going to have to do.
Chris: But overall, I think we covered it with a basis and did more for users on the
Chris: whole, for most users that are online.
Brent: Well, I've been hanging out with my parents a lot lately, and they're just as
Brent: big music folks as I am, so they have...
Brent: Years and years and years and years ago, they bought a Bose SoundTouch 30,
Brent: which I guess, I looked it up, I can't believe this, was available from 2013
Brent: to 2014. So, only for a year somehow, but they're around. I've seen them around quite a bit.
Brent: And they use this thing daily. They're just always music playing off this thing,
Brent: and it's the kind of speaker where you can, you know, have little presets.
Brent: And they're not super technical, but.
Brent: They can go, hey, I'm angry. You might not understand. You're in a different country.
Brent: But so they've used the heck out of this thing. It's been a great speaker.
Brent: Sounds great. It's not too huge. And like, it just works.
Brent: Except Bose announced a few months ago that they would stop supporting this speaker.
Brent: And what that means is that any of the presets you had or any of the streaming
Brent: you were using on this speaker would just stop working one day.
Brent: And that day happened just a couple of weeks ago, the 5th of May.
Brent: Oh, no. And I have not seen my parents that angry in a while about a product that they purchased.
Brent: Because it's a thing that's worked forever. They never had to,
Brent: you know, they set it up once and it just kind of worked.
Brent: And all of a sudden one day they went to do their morning routine of putting
Brent: the radio on and it doesn't work at all.
Brent: And they can't do anything about it. They don't understand why.
Brent: They never got any you know an email or whatever saying that they're so but
Brent: we've seen this happen over and over and over it reminds me of the first time
Chris: meme oh your first time huh.
Brent: Well some of us has been there before so when they bought this thing way back
Brent: then this is the exact reaction i had was like oh it it seems great now but
Brent: we you know been talking about this kind of thing happening for the last 10 years at least,
Brent: So I thought I might try to help them with this thing, because like now it was
Brent: just basically mostly a brick as far as streaming anything goes.
Brent: But you could still use it for Bluetooth, which is the main way I was using
Brent: it when they weren't around.
Brent: And like an AUX connection, but that's never how they were using it.
Brent: So I did a little spelunking around our dear open source communities.
Brent: And it turns out I'm not the only one who wants to solve this.
Brent: And a lot of people have been working quite a bit on this since that announcement,
Brent: because when Bose announced that they were going to stop supporting this thing,
Brent: there was a massive upheaval.
Brent: And they decided to open source some of the APIs for this speaker or this series of speakers, at least.
Brent: And that just has enabled the community to go nuts and make all these tools
Brent: to bring back the functionality to these speakers.
Brent: So from what I've seen, the idea is to just make them as useful as they were
Brent: previous and not need bows in the middle, which maybe arguably should have been
Brent: how it was designed in the first place.
Brent: But we're here now, and luckily, this thing's not trash, because these projects
Brent: are well along, even in a couple months.
Brent: And I decided to implement this thing. Maybe I can just rescue my parents' mornings with music.
Brent: Huh. And I decided to look at how to accomplish this, because I was like,
Brent: I don't know, maybe we can use Home Assistant, like an integration or something
Brent: that can stream music to this thing.
Brent: That's always an option. But it turned out that, well, of course,
Brent: this thing just runs Linux, right? Oh, no kidding.
Brent: Of course it does. And so there are questionable design decisions.
Brent: Like, for instance, they just have Telnet access. Yes.
Brent: No authentication needed or anything. Yes.
Brent: Good, good. I mean, that's good for you. The method I used to get into it is,
Brent: I was like, well, I'm not that familiar with Telnet. I want to use SSH.
Brent: Turns out you could just put an empty file named, you know, remote underscore
Brent: services onto a USB drive, plug that in the back of the thing because it has
Brent: USB, which I don't know if it should.
Brent: And then it just enables root access to this box. Yep, I love it when they do
Brent: that. With no password or anything. Yes.
Brent: So with no password or anything, you just message this thing. What could go wrong?
Brent: Questionable maybe security practices but it's a benefit for us because this
Brent: thing was super easy to get into um,
Brent: i decided to well there's a variety of projects that are solving this in interesting
Wes: ways so um like more than one that i addressing this particular,
Brent: like yeah wow there are various approaches, I guess you could say.
Brent: The one I leaned on after doing quite a bit of research is called Aftertouch,
Brent: which is, you know, sound touch after they canceled the sound. Anyways.
Brent: And it is quite complete in the sense that it has excellent documentation and
Brent: allows various options for how to get into the speaker and,
Brent: change basically some settings in a variety of ways so that you can host the streaming yourself.
Brent: So instead of Bose being the person in the middle that sends the streaming services
Brent: to the speaker, you just have either a NAS or a Raspberry Pi.
Brent: You could even use a VPS because they have some TLS certificates that work wonderfully with this thing.
Brent: But the other thing is you could just run this software on the speaker itself
Brent: as well because it's just Linux.
Brent: So it can just be standalone, which is amazing.
Brent: I thought it was really well designed because Aftertouch offers a lot of options
Brent: for how to install this in a variety of places.
Brent: So they have a Docker setup, also just a native systemd setup that,
Brent: of course, is the way I went with NixOS.
Brent: But they also have a Pi quick installer. So if you have a pie going already,
Brent: you just run one command and it sets everything up for you, which is pretty sweet, I have to say.
Brent: So one of the methods to solve this is to do just a DNS redirect for the BOSE domains.
Brent: That's one of the simpler ways
Chris: to do it, let's say. Because it's still reaching out to their servers?
Brent: Yeah, there's like, I think three of their servers is constantly reaching out
Brent: to to try to gain information about which servers are available,
Chris: etc. And then they just shut down the servers on their end. Yeah.
Chris: But they left it just sitting there blasting your network. I mean,
Chris: I know it's not a lot of traffic, but just the principle of it. Well, I know.
Chris: Interesting. So you intercept that basically by screwing with the DNS.
Brent: Exactly. And you can do that a variety of ways, right? You can just do it on
Brent: your router or whatever you want.
Brent: But it has to point to something. So you want to run aftertouch somewhere.
Brent: So I decided to run on the little NAS that I have behind me.
Brent: And that was a wonderful way to do it. But I didn't intercept the DNS.
Brent: What I did instead, as the project suggests, is because this thing just has
Brent: open root, once you plug in a simple little USB drive,
Brent: you can go in and just change the DNS entries and point them to where you need them.
Brent: So you don't even need to intercept them. You just tell the speaker, go look here instead.
Brent: And AfterTouch supplies basically a couple things. So one thing is you can...
Brent: Use a web UI to do all of the migration of the speaker.
Brent: So as long as you have the service running and the speaker's on the same network,
Brent: it'll just auto-check the speaker, and then there's a big migrate button,
Brent: and that'll change all of the entries for you, which is awesome and makes it super, super simple.
Brent: So there's that part, and then it also provides a bunch of access to streams
Brent: and stuff. So you get the exact same functionality, and you don't need both at all.
Brent: Or any experience. Wait, so you tell me you can't go to a restaurant and order moose?
Brent: No. Zero percent. That genuinely surprises me. I figured there'd be a plethora of moose meat.
Clips: There is. You just gotta get on the underline moose network.
Clips: You gotta go to the dark meat market or you gotta harvest it yourself.
Clips: You guys are rugged up there. Well, yeah. Yeah, and the rules are really interesting.
Brent: You can't sell it and you can't give it away except for to someone who helped
Chris: you with the harvesting process.
Chris: I don't know how you proved that. So, like, you're saying, like,
Chris: up there, PocketMeet Carr would be a criminal? Hmm.
Chris: Yep. Wow. His entire identity, illegal. I know.
Chris: Not his long tradition of open source contribution. His identity is PocketMeet.
Chris: As far as the context of the show is, mostly, yes.
Chris: Not as, you know, conference organized. No, we know Carl the individual.
Chris: My wife calls and counts on Carl.
Chris: But, you know, it comes to mind because I love the pocket meat. Don't we all?
Chris: And then recently, there was some vulnerabilities and some disclosures,
Chris: and they introduced a new room version for Matrix Rooms. Version 12. Yeah.
Chris: That requires you upgrade every single room, every public room,
Chris: and then the individual users of the rooms need to move to the new room.
Chris: And the old room gets marked read-only and then discarded.
Chris: So it takes a lot of coordination with end users because we essentially have
Chris: to put on blast, hey, everybody, we're going to go through and upgrade all our
Chris: rooms, and you're going to see a link. and you've got to move,
Chris: otherwise you're going to get left behind.
Chris: And if somebody doesn't check Matrix for a couple of weeks and we make that
Chris: transition, they get left behind.
Wes: Also means, you know, if you have certain aliases set up, those could break,
Wes: and bot integrations might need to, you know, if they've got certain things hard-coded.
Chris: And so when this came up, you know, I honestly, as of last week,
Chris: started thinking to myself, what if we just shut this thing down?
Chris: And we took four or five of our most active rooms and we set them up on matrix.org,
Chris: and we just threw our hands up and said we're done because really we could use
Chris: to, you know, cut a few things out. We got too much going on.
Chris: There's things like that, right?
Chris: And this is kind of the direction I was going in for the last week or so.
Chris: And I thought, okay, it's probably time. It's been six years.
Chris: It's been an interesting experiment, but I think we would do this differently today.
Chris: And then the Discord news dropped. We got the Discord bomb. Wow.
Chris: Where Discord announced, starting next month, it's rolling out mandatory age
Chris: verification. First, you're going to try to figure out how old you are.
Chris: And then when it fails to figure out how old you are, it will ask you to scan
Chris: your face or upload government ID.
Chris: And it's using a third-party vendor that people are not very comfortable with.
Wes: They have, I guess, a couple different ones, depending on country.
Chris: Yeah, and I looked into a couple of them.
Chris: One of them has some pretty gross connections to things in the news at the moment.
Chris: Just leave it at that. But there's a lot of things I don't like about it.
Chris: And it's not just me. The community seems to be reacting very strongly to this.
Chris: And my very cynical take on this is that simply Discord has done the math and
Chris: they realize that the people that they are going to lose will be worth it.
Chris: Because the people that they retain and gain are going to be verified,
Chris: age ID'd, and so easy to dice and slice and sell to advertisers.
Chris: Because now you have a quantifiable, knowable demographic so you can advertise
Chris: them pills or alcohol or cigarettes or in-game purchases if they're a kid, right?
Chris: That information is extremely valuable to advertisers.
Chris: And so once you have verified users, they're worth way more than unverified users. So screw them.
Chris: Let them quit. Let them go use something else because we'll just have these
Chris: really profitable verified users And even though it'll be less users,
Chris: it'll all work out over time.
Chris: And I think that's my cynical opinion, but I think that's the direction they've chosen.
Chris: And that made me realize that not only should we be hosting our own matrix server,
Chris: but we need to be hosting our own matrix server.
Chris: So now, not only are we keeping our matrix server, but we are going to double
Chris: down on our matrix server.
Chris: And I want to talk to you why you should consider something other than Discord,
Chris: including matrix. And I'm going to be honest with you that it's not perfect.
Chris: But self-hosting isn't necessarily about conveniency. I'd say it's more about
Chris: agency, optionality, flexibility.
Chris: So when these types of things happen, you aren't impacted by them.
Chris: And if you think about it from a podcaster standpoint, I'm talking to my friends
Chris: out there that tell people to go use Discord.
Chris: Now, you're asking your community to go bio verify themselves and make them,
Chris: even more vulnerable to a privacy breach. And Discord's partners have already
Chris: had this happen once before in October of last year.
Chris: So now as a content creator, when you're telling people to go sign up on Discord,
Chris: you're telling them to place their private information at risk so that way they can interact with you.
Chris: I'm not willing to do that to this audience. Matrix doesn't force us to do that.
Chris: And to be honest with you, if you want, fine. I don't think we have a problem
Chris: with it. If you want to scan your face and go play on Discord, have Adihoss.
Chris: But we feel like there should be an option. And if we don't do it, who will?
Chris: And it just simply comes down to that. And it's that sort of flexibility that
Chris: you saw Mastodon take advantage of when Elon purchased Twitter.
Chris: Master dawn went from barely a blip on the radar to a legitimately large,
Chris: fediverse a real fediverse and a social network because it was ready it was
Chris: there for the moment and i think this is matrix's moment right now and it won't
Wes: replace everything no of course not,
Clips: the other thing if i were building a personal site today and i'm wondering if
Chris: you thought about this you probably did,
Clips: i don't think I'd want to go through the expense or hassle of setting up a VPS
Chris: with a database and NGINX.
Chris: And so did you think about how to host it too?
Wes: Well, I knew that a lot of people use just static site hosters like,
Wes: I guess, GitHub does their pages and Cloudflare has some and,
Wes: you know, a bunch of these are popping up all over.
Chris: So you did consider it. You don't have to tell me what you did yet,
Wes: but I'm curious if you considered it. All right.
Chris: 100%. I knew I wanted to do this because I'm spending, I don't know what it
Chris: is, like $150 a month for mail and hosting of my current website,
Chris: which doesn't serve me. Yeah, okay. So I was like, this is a complete waste
Chris: of money. What am I doing? We should be doing more with that box is what I'm hearing.
Chris: Well, exactly, right? And so I knew I wanted to not do that.
Chris: And I knew I needed just a really simple website that didn't,
Chris: you know, I didn't need to host photos and all this media or stuff anymore.
Chris: So as simple as possible was my goal.
Wes: And turns out you can go extremely simple these days.
Chris: And it's still really quite effective, you know, back in 2012 that you'd have
Chris: to write an HTML page or something like that. So I knew I wanted it to be hosted
Chris: as simply as possible. Okay. All right.
Chris: So you didn't go with Hugo. I'm hearing the but in the sentence.
Chris: You didn't go with Hugo. So tell us where you did end up. Did you pick up on that? Yeah.
Brent: Well, I started with some explorations, like.
Brent: Well, okay, I'm going to be honest. I used the robot to help me,
Brent: and I used the heck out of DeepSeq v4 Flash, but to do some explorations.
Brent: Literally, the opening question was, hey, I think I want to build a website
Brent: with Hugo. Should I? And what are the alternatives?
Brent: Because, like, I have an idea. Maybe it's the wrong idea, right?
Brent: Someone definitely knows better than I do. So it turns out even compared to
Brent: when we did the website a couple years ago, there are new alternatives that
Brent: are really, really cool that are kind of in the same ballpark.
Brent: So the one that kind of caught my eye was Zola.
Brent: Okay. And one of the main reasons it caught my eye was that it's written in
Brent: Rust, of course. Oh, it is, is it now? Uh-huh.
Chris: All right. Well, if you, hold on. Would you like it? I would.
Chris: He's earned it. I would very much. There you go.
Brent: There you go. Ah, see? It just feels like success.
Brent: So Zola. Yeah, Zola, which, you know, is a fast static site generator written
Brent: in Rust, they say. I was like, that seems really simple and exactly what I need.
Brent: But the benefit of using a little bit of AI to help here was that I was like,
Brent: well, compare these for me.
Brent: And let's write a little snippet because I want the simplest website to maintain
Brent: as possible and to edit as possible. I was like, give me a markdown file,
Brent: and that's basically all I want to do.
Brent: And so I had to make some snippets side by side.
Brent: Let me compare them. Oh, okay. And Zola was just simpler. I don't know.
Brent: It just felt better, and the technology seemed good.
Brent: And the author wrote a note that I thought was really important, because they said.
Brent: And I wrote Zola and its Terra engine from an intense dislike of the insane
Brent: Golang template engine, and
Brent: therefore of Hugo, that I was using before for about six plus websites.
Chris: I mean, sometimes you need a muse, a motivation, as it were.
Wes: Development by spite goes a long way.
Brent: And that quote alone made me go, hmm, all right, I'm going to try something
Brent: new then. We'll see how this goes.
Chris: Turns out it went pretty well all right so zola z-o-l-a and you can find it
Chris: at get zola.org what i what i looked at it,
Chris: a couple of things jumped out at me that seemed like you're obviously going
Chris: to like um obviously the markdown stuff but it looks like the actual.
Chris: I don't know, size of it is pretty small. Like it looks, you could get down
Chris: to a single executable to build the entire website if you want.
Chris: I have to imagine that simplicity also spoke to you.
Brent: Yes, and it was available in Nix packages, which also deeply spoke to me because
Brent: it meant I could just try it without really needing to install anything like that.
Brent: It's such a beautiful, Nix OS is such a beautiful thing. All right,
Clips: well, in the number two spot is a first timer.
Clips: Didn't even make it into the tuxies last year.
Chris: At 16% of the vote for the best Linux desktop of 2022, Nix OS.
Clips: Nix OS, the number two spot. Not rigged by Chris at all, right?
Clips: No, no, no, no, no, no, of course not.
Chris: And for the first time ever, the
Chris: big winner in our number one best desktop distribution of 2023, Nix OS.
Clips: That's crazy. What? How did it go from barely never showing up in the last year
Chris: it shows up in the charts and now this year it's the number one?
Chris: I mean I know we talk about it a lot but we didn't vote.
Clips: No. I was just going to say how many times did you vote? I didn't vote.
Clips: Search for control F next. Okay vote. No.
Clips: I've got to think that the versions
Wes: of us that founded the tuxes would not have expected this. No. No.
Chris: And when we started this four years ago wasn't even on our radar the best desktop
Chris: distro of the year in 2024,
Chris: Ubuntu with 10% Arch with 11% Fedora with 14% Asahi Linux coming in at number
Chris: 2 and the number 1 distro as voted by our audience,
Chris: is once again Nix OS at 21% of the votes.
Chris: Nix os asahi coming in at number two wow,
Chris: how did that happen unbelievable do you all really have m-series out there running asahi linux,
Chris: i thought i was the only crazy or are we just really impressed with what they've
Wes: been doing as a community could be could be that there is a some of that signal
Chris: in here too they have had a great year congratulations to them that's wow that almost never happens.
Chris: Asahi at number two, Nix OS still holding its number one position.
Chris: So the award technically goes to Nix OS.
Chris: But 18% for Asahi Linux, 21% for Nix OS.
Clips: Crazy. I did not. I did not expect that to happen.
Brent: Yeah, when we started with the website project to rebuild jupiterbroadcasting.com
Brent: using the community and using best practices, which meant I had to learn Git.
Brent: But as you'll remember, I was like for a couple of weeks there,
Brent: just like deep diving into how Git works on the back end, how best to use it,
Brent: because I felt like I hadn't necessarily had the experience before.
Wes: Yeah, that was one of my favorite weeks ever.
Brent: Now it's just a daily tool. Things seem to happen. And back then,
Brent: I remember thinking, well, given my deep lean to privacy and hesitation around trusting Microsoft,
Brent: certainly I looked into what can I self-host myself.
Brent: And these days, I am not putting any of my personal stuff on GitHub,
Brent: mostly because I don't trust myself to not throw keys in there and stuff at this point.
Brent: So I have looked into alternatives Forge Joe and at the time Get T and those
Brent: options it felt at that point a little,
Brent: too powerful for what I was looking for which is just a little bit of posting
Brent: of some code but these days.
Brent: I think I need to revisit that I determined back then that I probably didn't
Brent: need it but given workflow changes recently and using it daily and how that
Brent: might solve some problems for me.
Brent: I think it's time to move. So I'm looking not, I haven't been looking actively
Brent: at changing it, but I've been thinking actively about the implications of using GitHub on the daily.
Brent: Yeah. And so I'm looking forward to hearing what Wes can implement for us.
Chris: I find myself on the, I'm on the same path. It's like, well,
Chris: I'm only using it for this. Well, I'm only using it for this.
Chris: Well, now I'm only, I'm only using it for these three or four things on GitHub in particular.
Chris: And some of my systems, like my servers, I just use Git locally.
Chris: It's fine because I have a different backup strategy for that.
Chris: But more and more of my projects have been drifting to GitHub.
Chris: All right. So what have you been cooking on in the background there, Mr. Payne?
Wes: Yeah, well, it started, I mean, I've done multiple, I've had a lot of stuff in Git.
Wes: And I've used, you know, GitLab and various things. And there's a bunch of simple,
Wes: you know, back-end options for this simple web UI is just on top of Git or that
Wes: kind of thing. But for me, it got more serious, because I had been mirroring stuff to GitHub, and.
Wes: I had my own backups of a bunch of my repos. Sure, yeah. They added more easier
Wes: private repo support without having to pay a few years ago, so that was one thing.
Wes: But when we started playing more with OpenClaw, that project is just such a
Wes: mess, especially just as it moves and things change. I was like,
Wes: there's no way, not only do I need to have this running on Nix OS,
Wes: but it just all needs to be in Git, or I'm going to drive myself insane.
Wes: But I didn't want all of that to be public.
Wes: And I wanted to be able to have, because it was going to be like an agent doing
Wes: stuff, and I was going to want to be like reviewing its changes and that kind
Wes: of stuff, I wanted something that had the features of a forge.
Wes: You know, not just code, but like actually something where I could do PRs and
Wes: go review code, and maybe in a way that had a structured API.
Wes: And so I started looking into Forgeo.
Chris: I like all of those things. Yeah, you're right. Something where you could have
Chris: pull requests, because why not? I mean, if you're going to lean into a workflow
Chris: to manage your infrastructure, might as well.
Chris: And something that has an API means that you can integrate it with agent workflow.
Chris: So how are you running it and how far have you gotten with it?
Wes: Yeah, so I've been running for a little while. The Bayer Forgeo stuff's been working great.
Wes: It has really nice NixOS support. So, like, the abbreviated history is,
Wes: there's, like, a really simple tool called GOGS, G-O-G-S, that is super small,
Wes: tiny, like, just a clean little UI, and then at some point,
Wes: like, 10 years ago, that got forked into Gitia,
Wes: or Gitee, however you're supposed to say that, and then there's been drama there
Wes: with, like, the company and the people behind it, and so that eventually led
Wes: to a soft fork of Forgeo, which is also the thing that is powering and developed by the Codeberg folks.
Wes: And then at some point, that soft fork became a hard fork. So there's a lot
Wes: of sort of vague compatibility, but all kind of going in their own direction. I see.
Wes: But what's neat about it is it really is kind of just like as close to an open
Wes: source GitHub in a box as I think you could want. Like if you go with something
Wes: like GitHub or GitLab, right, it's very enterprise-y.
Wes: And Forgeo felt kind of just right for like HomeLab, self-hosted,
Wes: maybe like a bit of actual infrastructure. It could scale up.
Wes: I mean, it sounds like the Fedora team is moving from, or some of Fedora at
Wes: least, is moving from Pazure, their own Forge, to Forgeo.
Wes: So it can scale up to pretty reasonable-sized organizations,
Wes: but it's also still just like, you know, a Go binary that can use SQLite,
Wes: or it can scale up to being deployed. Like, I'm doing it with Postgres and a
Wes: NixOS module because it has great NixOS support built in, too.
Chris: I mean, the interface, as you're speaking, I'm kind of going through it. it.
Chris: Looks like you're looking at a GitHub project when you go to somebody with a
Chris: proper readme and all of that. It's...
Wes: Yeah, and if you're used to using GitHub, you'll have no problems adapting.
Wes: It doesn't have everything. Like in particular, it does not have Gists or snippets.
Wes: I think there's a PR that's in progress, but I don't think it's merged yet.
Chris: So you don't get everything. Well, OpenGist is simple enough that I could still
Chris: see running that as a side service.
Chris: The big one for me would be Actions.
Wes: Yes, and so it does have Actions, and I've been working on setting that up actually
Wes: somewhat just this week. So I finally got it going.
Wes: What's cool is you have, they're not necessarily GitHub compatible,
Wes: but they are very GitHub familiar. So they are similar into the actions format,
Wes: similar YAML files, and they have a similar runner concept. So I guess...
Chris: So Action is, it's like a reusable piece of code that runs on the Forgeo server,
Chris: or Forgeo, or however you say it, or on GitHub, whatever, right?
Chris: So could you, do I have that, right? Like, can we explain what an Action is
Wes: real quick before we get too far? Yes, and so this is connects to sort of the
Wes: CI, CD, continuous integration, continuous delivery.
Wes: And GitLab probably, like, gets some credit for being one of the first Forges
Wes: that really built this in with their own GitLab CI stuff.
Wes: And the idea is there's just a lot of automation. If you want the code to be
Wes: the source of truth, then it makes sense to drive stuff as events off the code.
Wes: And so if you want to push, then maybe you're pushing to a new PR and you want
Wes: it to go run the tests for you automatically and let you know if they pass.
Wes: Or maybe you have a lot of contributors of different levels or different knowledge
Wes: and you want to run some linting and formatting checks to make sure that random
Wes: PRs meet the standards of the project.
Wes: And that can scale all the way to you've merged your PR and now you build your
Wes: official package and you push it to or your container and you push it to the
Wes: registry or you release it as like a release or a tag.
Wes: Or that can all go all the way to trigger the deployment code.
Wes: Right. And so this is how a lot of the community website, Brent,
Wes: you were talking about our great community powered website and it uses actions.
Wes: Right. So it'll go when we have our scraper run, it pulls, it goes and scrapes.
Wes: And if it finds new episodes, it makes a PR with that. and the PR can kick off
Wes: actions to go build the site and make sure it builds properly.
Wes: And on some of them, it can even go spin up a whole preview website that you can go look at.
Wes: So you can really scale it from just run like a basic linter on your code all
Wes: the way up to like go do stateful deploys, depending on what you want to do.
Wes: But that's the little hook. It's basically you have some kind of way to trigger
Wes: it, be that a push or a code change or some action in the repo or a manual trigger or web hook.
Wes: And it is an automation that is instantiated with the state from your repo so
Wes: that it already has the code and it can do stuff with it.
Chris: And I have like a basic one that I've been using a couple of things that I haven't,
Chris: I really haven't explored it much, but I've been finding it very useful in that
Chris: I have a couple of projects that I'm downstream of and I pull them and I build
Chris: packages for them using a GitHub action.
Chris: So then when I update my local system, it just pulls from my repository instead
Chris: of the upstream one, which has like all this other, all these other dependencies
Chris: and crap that it auto installs that I don't need.
Chris: But it just helps with, you know, just small things like that.
Chris: So I have a package ready for me to go when I do an update and it runs like twice a day. for me.
Chris: I want to ask the audience in particular what tools you would have used to figure
Chris: out what's going on with these Wi-Fi problems we had.
Chris: And our solution was just remove as much Wi-Fi from the picture altogether.
Chris: But this was extremely crowded. I'd say on the low side, there was probably
Chris: 30 APs that we could pick up.
Chris: And some of them were pretty strong. And some of them seem like businesses, AP1, AP2, AP3, AP4.
Chris: And then others were obviously residential because it's a mix of business and residential.
Chris: It's business on the first floor, residential on the second floor right and
Wes: like the open you know the the one isn't like crazy underpowered or anything
Wes: i don't know if it's like blasting anything out but,
Wes: it fine and we could see things that were at least as strong as it right there
Chris: and it was sitting next to us yes right there at the desk so i would like to
Chris: know what you would use to troubleshoot and analyze wi-fi,
Chris: in this situation is there a particular tool that's beyond just wi-fi analyzer,
Chris: or am i discounting wi-fi Analyzer on Android, if you could boost it and tell us what you would use.
Chris: Because I think if we did this again, that would be a tool I would like to have
Chris: in our toolbox to troubleshoot. Because I could see that being an issue when
Chris: we go to places like this.
Chris: And we were kind of left just blind with what was really going on with only
Chris: what we could tell just by, you know, what was in the one and with the tools
Chris: in the one and what we had on our phones or our laptops.
Chris: So that was, you know, a challenge. But I think once we moved over to USB and
Chris: Wes got a nice little basic config going with DNS mask and DHP and all of that,
Chris: we had started making some real progress finally on the networking.
Chris: Well, progress has been made. We have the networking all set up on the Nix host.
Chris: It's doing DHCP and DNS, and it's routing out quite nicely. And we're using
Chris: now the OpenWrt1 as an AP that's connected to the NixOS box.
Chris: And I could not tell you why, but our throughput has gone from,
Chris: at best, 8 megabits to now 60 megabits. We're not at the 80 we should be, but we're a lot closer.
Clips: Do you have any thoughts on why? Blame Nix. in a good way.
Wes: Or the magic of a full Linux kernel on x86? I don't know. But we're going to
Chris: take the W where we can take it, and we're going to get Home Assistant spun up.
Chris: So we're working right now on getting a bridge interface, so that way Home Assistant
Chris: OS can run in KVM, but essentially get link-level access to the LAN so it can
Chris: find all the stuff it needs to find.
Chris: And we're setting up a little Home Assistant config, and then a VM,
Chris: and then we'll get a booting. I'm looking right now because Wes is doing the rebuild right now.
Chris: That's right, yeah, doing a boot command, getting ready to reboot,
Wes: maybe with a new fancy bridge actually working?
Clips: We'll see. Yeah, we can sometimes get it up, and sometimes it just gets shut down by the system.
Chris: But I think this reboot's going to do it, and then we'll have Home Assistant
Chris: up and running because it's just the image.
Chris: Once the VM starts, now we get Home Assistant configured. So we're really close.
Wes: Boy, you know, I think we were losing it a little bit there.
Wes: Clearly, we were getting hungry. We'd kind of been going in circles for a while.
Wes: I didn't mention it before, but I think it's worth saying that part of the benefit
Wes: of moving things over to NixOS was making sure you didn't have to spend any
Wes: more time in the OpenWrt1 web interface, which I think.
Wes: Maybe might have cost you some sanity.
Chris: I realized this about myself in the past, too.
Chris: I seem to have a threshold of fiddling with GUIs, as I put it.
Chris: And I've hit it before with TrueNaz. I've hit it with PFSense.
Chris: I've hit it with Proxmox.
Wes: We would get to a state where you were trying to set a particular value that
Wes: you'd know you'd seen where to set it, but then we're not that familiar with
Wes: this UI. We used it for one day recently, right?
Wes: And then so you're trying to hunt through the entire UI to go find it on which
Wes: page and which button to get to that setting screen. I've already spent more
Chris: than an hour on this, and I thought this would be a 10-minute thing,
Chris: right? And it's like, I just want to look at it all on one screen.
Chris: I just want it in a config all on one screen. And then I don't have to hunt like this.
Wes: So we thought Nix would be the opposite experience. And for the most part,
Wes: it was, except for this dang bridge.
Wes: We would reboot. The bridge would appear. And just for background,
Wes: right? So what we're trying to do is run Home Assistant in KVM LibVirt virtual machine.
Wes: Obviously home assistant wants to talk to all the stuff on your network so big
Wes: part of it we were going to make a virtual switch a bridge on the linux host
Wes: and then put the ethernet address
Wes: that we're using to talk to the wi-fi as the backbone of the network
Wes: in as a slave to the bridge and then that would be able to
Wes: make sure that the vms that get added and are also added to the ports of the
Wes: bridge can talk automatically to the network and it'll just use all the same
Wes: sort of dhcp setup up and just get,
Wes: a regular ip on the network the end result being home assistant to,
Chris: everything on the network just looks like another device directly on the network
Chris: which is that link layer you really need for home assist to do all its magic
Wes: but it would pop up we would see it coming online successfully dns mask was
Chris: happy about it there's our br zero we've got a bridge great
Wes: and then it would disappear a big,
Clips: juicy van.
Chris: Okay this is genuinely perplexing it's got to be vert manager something's messing
Chris: with us but we reboot the system the bridge interface comes up you can even,
Chris: list interfaces and for a few seconds you'll see it we have the right ip address
Wes: i mean i bet yeah that's mess was happy for a moment and then i don't know 20
Chris: seconds after the system's loaded the interface shuts down.
Clips: And we don't have Network Manager running on this system. Nope.
Chris: So that is weird. That's a little problem. We thought we just had fixed with that last build.
Brent: And yet it persists. This is exactly how network troubleshooting or,
Brent: you know, quote-unquote upgrading always goes when I try it.
Brent: This is why I hate networking. So did you boys just, like, keep at it and try
Brent: to figure this out and an hour later make progress? Or how did this go?
Chris: Well, we came up with a viable solution.
Clips: You know, sometimes you just got to let the machine take a look.
Chris: So we kind of threw our hands up and we threw the machine at it and said,
Chris: hey, LLM, review all the logs and figure out why our bridge keeps disappearing.
Chris: And sure enough, it found a correlation. I think it would have taken us a little while.
Chris: And it appears to be related to our USB connection to the MiFi that is our primary Internet connection.
Chris: When it goes down and then comes back up, the bridge is getting shut down and
Clips: then isn't starting again.
Chris: And we need to make that independent of the rest of it. So it has it lined up.
Chris: It says we can rebuild. So I'd say rebuild and reboot, and let's see if it works.
Chris: Oh, also, look here, it has a line suggesting that we add USB power management to help.
Chris: I think it just disconnected because we rebooted. That's why it disconnected.
Clips: And I think it takes a bit before the interface appears. Right.
Wes: And it might be just enough. It might be waiting until the host even starts
Chris: to negotiate before it even creates an interface. Because that thing also,
Chris: port, works for storage.
Chris: So it can do a USB storage or it can be a tethering interface.
Chris: So it may have to do some sort of negotiation.
Clips: I don't know how that works, but I do like that it found it.
Chris: Do we have a bridge? Oh, this is looking better. We have a bridge.
Chris: But the bridge has disappeared before so we don't know if we have a persistent bridge,
Wes: still there and we just got an IP on our MiFi upstream which is I think when
Wes: it was failing that would make sense,
Wes: I think we would have found that but we only have the we don't have a full graphical
Wes: environment here so it's not the best for reading through files of system delay
Clips: it's just on a console yeah reading through and finding that correlation I think that solved it,
Chris: so now we have a bridge Yeah, to really underscore that, what worked super well
Chris: is Wes was physically at the console.
Chris: You can imagine what that's like, a little headless server that we have a monitor attached to.
Chris: And then I'm on my little laptop, and I'm SSH'd in, and I have to give a shout out to OpenCode.
Chris: This is a killer LLM2E that really made this quick work, because it just was
Chris: able to review the logs super quickly, find the correlation,
Chris: and be like, well, here you go, dummy, this is your problem.
Chris: This is the fifth annual Unplugged Tuxies, and once again, we've asked our audience
Chris: to vote on their favorite Linux distro, the best desktop environment,
Chris: the server distro that beat them all, and the best self-hosted app of the year, and so much more.
Chris: Friends, this is the 2024 Tuxies from the world's largest Linux podcast,
Chris: as voted on by our community.
Chris: Year five begins now.
Chris: Yeah, I'm disappointed that it wasn't Home Assistant. I have to be honest with you.
Chris: I think Home Assistant is just not a – it's just people don't appreciate how awesome it is, man.
Chris: But really, you know, we can talk about text editors and stuff,
Chris: but Home Assistant has changed my life.
Chris: Home Assistant came in at number three with 19% of the votes. Home Assistant.
Chris: Number three, I just, man, Homelessism is like one of my top five open source
Chris: projects. It's 80% of what you talk about.
Chris: Especially, especially just to you. And this one, this one is undeniable.
Chris: Coming in with 28% of the votes.
Chris: Our number one best self-hosted app of the year for 2023 is NextCloud.
Chris: 28% of the votes, which means Nextcloud winning two years in a row? Hall of Fame time.
Chris: So this year, though, things have really switched. Nextcloud has gone to the
Chris: number four position in 2024. It's gone from number one to number four at 11% of the boats.
Chris: Jellyfin has also slid down one notch to number three with 18% of the boats.
Chris: Did not see that coming. Did not see that coming. And then, rocketing up the
Chris: charts, out of nowhere, Image comes in at number two.
Chris: Two, with 19% of the votes, the Google Photos self-hosted alternative image
Chris: is just taking the community by storm.
Chris: And then, number one, with 21% of the votes, it is Home Assistant.
Chris: The Home Assistant Project. Finally!
Chris: After five years of the tuxies. I think it's been close a couple times.
Chris: I have been waiting for this moment.
Chris: This is a life-changing family improving,
Chris: world improving project and they just go from strength to strength,
Chris: they just recently released the home assistant voice preview hardware so you
Chris: can do fully local voice control with a 60 puck that has like an ipod click
Chris: wheel on it that also has a speaker port and it can be,
Chris: used as a media endpoint for streaming around your house and voice commands
Chris: all local totally private,
Chris: so happy to see this and I think 2025 is probably the year you boys have home
Chris: assistant running too I feel like it's going to happen.
Chris: I am. See, this is going to make you cancel the tuxies just so they keep the wind.
Chris: Yes. I can see it in your eyes. Yeah. This is it. This is, oh,
Chris: man, this is good. I remember the first tuxies. I was so sad to see where Home
Chris: Assistant was on the list.
Chris: So I pull into the garage, and I'm thinking everything's going to be fine because,
Chris: you know, it's only been 60 degrees outside, so I don't smell like I have to worry about the heat.
Chris: And I open my car door, and immediately I can tell something's wrong because
Chris: I don't hear the fans of the server.
Chris: Server's off. I haven't shut it off. No. And I look around. How's anyone watching,
Chris: you know, Star Trek? I know. Actually, I watched Grand Tour off it last night, rest in peace.
Chris: And I looked over and I saw my extension cord that has the built-in LED. The LED wasn't lit up.
Chris: So I knew I had a power outage in the garage. But what was strange about it,
Chris: is that the garage door opened just fine. The lights were on.
Chris: But yet the server was out. And then I quickly realized, oh,
Chris: that probably means the fridge and freezer are out.
Chris: So I go over to the GFI. Well, first I check the breaker box.
Chris: Nothing's popped. Everything looks good. One thing looks like it might be a
Chris: little weird, but it's just, you know, probably the shadow. So I flip it.
Chris: Of course, that was the studio.
Chris: So reset the power to the studio.
Chris: A little stress test. And we'll see how that goes. Did we label those?
Chris: I thought we labeled those. Well, you know. You have to read the labels, Brent.
Chris: I was looking at the labels, but it looked kind of popped, but it might have
Chris: been the shadow, you know. So I'm like, okay, fine. I'll flip it. I know. I know.
Chris: And I listen. I don't hear anything. so i go to the gfi outlet where the server's
Chris: plugged in and i push in the i push it and it's been popped you know it needed
Chris: a good click click so give it the old click click and i hear.
Chris: And it's all off again like well that was weird let's do that again so i press it,
Chris: And then it's off again. Like, well, okay, I probably shouldn't do that a third
Chris: time. That's probably not a good idea.
Chris: So I'm like, well, I got the, this is how focused I am on the show.
Chris: I'm like, I cannot actually wrap my head around this problem right now.
Chris: I got a show to figure out.
Chris: So I had to go upstairs and I had to get more stuff into the dock.
Chris: And once I had like dumped my state into the dock, I then like very quickly
Chris: realized, oh, it's probably the freezer. You know, that's an old chest freezer.
Chris: Maybe something went wrong.
Chris: So I go back down and I start diagnosing and freezer's plugged into its own
Chris: outlet with its own GFI on its own circuit freezer's okay, cow's okay good,
Chris: I crack open the fridge where the LEP 400 beer is.
Chris: It smelled like a dead body was in there. No. It was rough. It was really rank.
Chris: You know, the kind of rank where, like, you have it open for three seconds and
Chris: yet the entire room stinks now. And then, like, anyway, so I'm guessing the
Chris: fridge must have died a couple of days ago. And it was in some sort of,
Chris: you know, state where it just eventually popped the circuit.
Chris: I'm guessing it was probably like this for a while just based on how bad things smell in there.
Chris: And then the compressor or something must have, you know, given up.
Chris: But I checked home assistant and it looks like things were probably down for eight hours total.
Chris: So, well, I think everything's probably gone in the fridge, but I think the
Chris: meat freezer is fine, which is really what matters.
Chris: But, man, it's just that creepy feeling that sinks over you when you step.
Chris: Because you're in your sealed car and you can't hear anything.
Clips: And then you open the door and it's like super silent in a way that it is not good.
Clips: You know immediately something's wrong. I'm running things here. I expect noise.
Wes: Yeah. Not too much noise, but the right level of noise. Yeah,
Clips: and I didn't have it. And something immediately was like, uh-oh,
Clips: what's gone wrong? And I start doing the math, and I look at the smart plugs,
Chris: because I have the server on smart plugs, which turns out to be very useful.
Chris: And out of all the things that were available to us, Jeff's mom's house was
Chris: pretty close to our location.
Chris: So we thought, let's go down there. We know that Jeff's had this van parked
Chris: there that he's been trying to get Brent to buy for ages.
Chris: But we don't truly know the state of it. We think it's in good condition,
Chris: but it'd be really good to get our eyes on it.
Chris: And then, hey, wouldn't it be fun if we just, for a couple of hours,
Chris: tried to get this bus, which is a van, parked there for six years,
Chris: if we could get this thing running again? Wouldn't that just be a fun adventure?
Chris: And sure enough, as we're pulling up, we're like, hey, Brent,
Chris: look at this van. Brent, check this van out.
Brent: And his eyes went wide. I was so clueless at that point because I,
Brent: you know, how this typically goes when we get together is we just have some
Brent: free time. Someone makes some crazy decision about where we go.
Brent: And then I just, I don't know, Wes, you and I are pretty agreeable.
Brent: We just tag along for whatever crazy adventure is going to happen.
Brent: And I had zero until the moment we pulled up to this thing. Zero idea this is what we're going to do.
Brent: And then it all just hit me. Hole lay. This is the van that Jeff's been sending
Brent: me photos about for the last two years, trying to convince me to take this thing
Brent: off his grandfather's hands out of the driveway.
Brent: And this, I mean, Chris, this is your fault. I'm completely blaming you because
Brent: for years now you've been saying, hey, Brent, you know what you should do?
Brent: I can't do it because I got kids and a big, huge rake, but I'm going to live
Brent: vicariously through you. And you should buy this little, I don't know,
Brent: a van or some kind of camper of some sort and just tour around the continent just on your own time.
Brent: And so this has been years in the making. You've been razzing me about this.
Brent: And like some of the first Bang Bus songs are just like continuing that trend
Brent: of just convincing Brent he should live a different lifestyle.
Brent: And sure enough, when we pulled up, it was like, oh, it's on.
Chris: It is on. Yeah. What we saw was a 1990s Dodge B250 camper van built in Canada
Chris: and modified into a camper van in Canada.
Chris: Interestingly enough and it had been sitting so it's rusted but it had real
Chris: potential and we are kind of like the Avengers team we came together Wes did the audio recording,
Chris: Brent and I started going through the RV features of the van and we kind of
Chris: quickly came to realization that,
Chris: you know it wouldn't be too hard to see if this thing's functional and so PJ
Chris: came in clutch because we needed a little electrical work since the thing had
Chris: sat for five or six years the battery was beyond dead we couldn't jump it we couldn't charge it.
Chris: But we needed to know if the motor turned. And so Jeff breaks out the old drone
Chris: battery. I mean, I'm talking like something that fits in the palm of your hand
Chris: and starts wiring it up to the van. This is what we've been waiting for.
Clips: Bubble, bubble, worries. Go ahead. Okay, turning on. Do it. Crank it.
Clips: Oh, that's way more power. Crank it.
Clips: There we go. It's smoking, but we got it. Yeah. Okay, kill it,
Clips: Brent. Kill it. We're good.
Clips: So I think we're looking. It's dead now, Brent. I think we're looking at a voltage
Clips: issue. Yeah, it's battery. Battery's dead. But it turned, though. Yeah.
Clips: Yeah, so the starters not get enough power. That's cool. It's already warm,
Clips: just a little bit. Dude, it was smoking, yeah. Well, that's the wire that,
Clips: yeah. That's all we needed to really find out for sure. Thank you.
Clips: Yeah, that's great. That's good news for the starters in perfect condition if
Clips: we can get enough voltage to it.
Clips: So we could run to one of the auto stores and pick up a battery.
Chris: And we did just that because the thing is, it was like in pristine condition
Chris: under the hood. The oil, it was just changed before it was parked.
Chris: Yeah, service before it was parked.
Chris: How often does that happen? Brand new transmission fluid. Brand new transmission
Chris: fluid in there. And so we knew it now would turn.
Chris: And I think PJ was like, oh, we could just call it good there.
Chris: And I'm like, now that we know, let's go get a battery. And so sure enough, we load up in the rental.
Chris: We go get ourselves a $180 California battery because this thing's big old V8
Chris: with a starter that just requires a ridiculous amount of power.
Chris: And we put a little bit of starter juice right down into the mouth of the engine,
Chris: right into the carburetor, so that way it's got some fresh juice to start with.
Chris: And we roll the dice to see if it starts. What do I need? We're going to crank
Clips: it. You ready? Yeah, crank it. What do you need me for? I'm just letting you know.
Clips: Whew, it's a bit. Are you ready Brent? It's a bit airy in here,
Clips: Mike. Fuck up. Yeah, you're gonna get a lot of dirt. If it turns, it's gonna blow a lot.
Chris: The doghouse is open inside, so it's right at Brent's legs. Like right at his
Clips: knees. You can put it back on. Are we ready? Yeah, we're ready.
Clips: Here we go. Sounds good.
Clips: Yes! Yes! Yes! Yes! Do some gas, Brent, go look at it. Yes!
Clips: Yeah, keep it going, because we're going to start getting the shit gas now.
Clips: Yeah, it's good. It's good. Breathing.
Clips: Woo-hoo!
Clips: I did get a little dirty, because it blew all over me, because the engine's
Brent: in the cab, which makes no sense to me. Yeah, well, that's why it's got a doghouse.
Clips: It's sweet. You can just touch it while you're driving down the road.
Clips: Well, yeah, you've got to be able to adjust to everything. Okay,
Clips: we're starting to get a little belt squeak But not bad,
Clips: Well, yeah, right Like, I mean, Star Trek, they got an engine room You just
Clips: got your engine room in your cab,
Brent: Well.
Brent: We hope you enjoyed that And now, the boosts.
Wes: First up from Puchawi, we've got the baller booster today.
Chris: Hey, that's why I got the baller.
Wes: Uh-huh.
Brent: Were you predicting a baller?
Chris: I was. I felt it coming.
Wes: 60,416 sats, no less.
Chris: Very nice. Thank you. That's no slouch. That is no slouch.
Wes: I've listened to you, Chris, every single week.
Chris: Wow.
Wes: Since 2010?
Chris: I'm so sorry.
Wes: I forget exactly. Forever ago. and I've never interacted with the show once before.
Chris: Wow.
Wes: Though I do have some Linux Action Show merch from back in the day.
Brent: Wow.
Wes: Nice collectors, Adam. This is a zip code, so put me on the map.
Chris: All right, Wes, are you ready? Are you ready? There you go. He's got it. He's got it.
Chris: Good job, Wes. I didn't know if you'd bring it for the holiday specials or not.
Wes: Uh-huh. I have a feeling about this one.
Chris: Mm-hmm. Good job. Good job.
Wes: Sense of where it might be.
Brent: Wes, is that a new map? Did you get a new map for this year?
Wes: I like to upgrade it from back to time.
Chris: Well, haven't you heard? Haven't you heard?
Wes: You guys have any guesses? Think Midwest. Hmm.
Chris: Hmm. Hmm.
Brent: Vancouver?
Wes: No. And you're just totally off base. No, come on. This is Coal City, Illinois.
Chris: Oh, okay.
Wes: Oh, wow. About 60 miles southwest of Chicago.
Chris: You know what? You know what? I was going to say potentially somewhere near
Chris: Chicago because we've got a few listeners in Chicago.
Wes: Yeah, Grundy County.
Chris: Interesting. Well, Punch or Puch?
Wes: Pooch? I don't know.
Chris: Okay, we...
Brent: Pooch-y.
Chris: Thank you so much for listening for so long. Now you've got to correct us on
Chris: that name pronunciation.
Wes: Yeah, that's the logical follow-up boost.
Chris: And, you know, I say one more check in that list of people on that...
Wes: Chicago meetup.
Chris: In that Chicago meetup area that we're thinking about. So thank you very much
Chris: for letting us know the location. Appreciate that.
Chris: And thank you for being our baller and a long-time listener, too. You know what?
Chris: I think he's also deserved a...
Brent: Next up, we've got Magnolia Mayhem with 3,000 zets.
Brent: I forgot to boost, so here you go.
Chris: And thus he remembered. Think about that for a moment. Think about that.
Chris: Just don't let it bake your noodle.
Brent: Interesting.
Chris: I know.
Wes: You know, what makes Magnolia great about many things, but somehow Magnolia
Wes: has constructed like a self-onus to boost.
Chris: Yes.
Wes: Which I don't think we're trying to put on.
Chris: The show appreciates it.
Wes: It works for us, obviously.
Chris: Right, exactly. Yeah. Thank you, Magdahlia. The facial's here with 6,000 sets.
Chris: I apologize for a more somber boost, but I wanted to let you know how much this show means to me.
Chris: My mother has recently gone through hospice, and as passed on,
Chris: y'all's voice was one of the things that could pierce the dark nights in the hospital.
Chris: I wanted to let the cast know how much this show means to many of us.
Chris: Thank you very much. I've got family in the hospital right now,
Chris: so I know exactly what you mean.
Wes: Sorry for your loss.
Chris: Thank you, facial hair.
Wes: Eric Bussin with $12,345.
Wes: Chris, I think you'll be curious on this one. I'm also a seasoned Farago user,
Wes: Farago, in live production and replacing it with Lead Stinger.
Wes: I started on your 696 wish list right after last week's show.
Wes: 0.5.0 has native pipe wire sinks.
Chris: All right.
Wes: Preview on a second card. osc keys across 40 boards and api fargo import.
Brent: There it is.
Chris: Shoot really fargo import,
Chris: All right. I'm looking at it right now. Thank you. He's going to use the Linux
Chris: Unplugged 69 wishlist scored. He sent us a report.
Chris: Oh, this is good. Oh. Oh, yeah. It does look good.
Brent: This is nice.
Chris: Deep Stinger, huh? Oh, my gosh. Look at him right here at the bottom with a
Chris: Knicks run. With a Knicks run right here at the bottom.
Wes: It's like you know us.
Chris: Is this the most amazing boost of the year, maybe? I don't know.
Chris: This is so incredible. You set up a website for us. Thank you.
Chris: Okay score we got to write that down.
Wes: There's the link to a 10 minute setup little trial.
Chris: We have got to write that down we've got to try that we've got to try that so good.
Brent: Well next up we have a boost from anonymous two two two sets oh would that be a row of ducks,
Brent: Chris I think you might like this one you might be curious about it the lead
Brent: stinger report again in case the link shortener gets blocked for you too here's a different link.
Chris: It did work nice thank Thank you very much.
Brent: Should I keep going for the next one? Tarasa boosted in a row of ducks.
Brent: Kudos to my Tiny Titan category opponents.
Chris: Now that is sportsmanship right there.
Brent: Very gentlemanly.
Wes: Nice play.
Chris: A colony example. A colony example. Thank you very much. Kyla Zoo comes in with $4.56.
Chris: Hey, Lup. I really love the show. I've been listening every week for about a
Chris: year now. Here's some value for value.
Chris: Just wondering the reasoning on why my Homelab entry didn't win or wasn't mentioned.
Chris: It was a sipping sage category. I'm fairly sure I estimated correctly at only 0.9 watts.
Brent: Oh, wow. Did we miss that?
Chris: No, I don't know if we did, but I think when we got down to the arguing and
Chris: the picking, we just kind of got lost through the shuffle.
Brent: We got heated.
Chris: Why don't we pull it up in the post-show bootleg?
Wes: Yeah, take a look in the bootleg.
Chris: This is our A Tasty Burger. Come on. That was it.
Chris: This is our biggest fear.
Wes: Indeed.
Chris: With the Holiday Home Lab is that somebody gets missed. Somebody gets missed.
Wes: Not our intention. We are just bad at it.
Chris: Well, yeah, we are going to try to build tools to try to catch more of that
Chris: next year. But, yeah, it's – and then the other thing is, like, we can only do so many.
Chris: But, yeah, we do love all of them. All of their – all our children. We love all of them.
Wes: And thank you for the boost.
Chris: And, okay, again, we are going to try to make tooling so we catch more of them.
Chris: And we are giving shout-outs. We have been for the last week and for this week,
Chris: too, giving shout-outs in the bootleg, too, for some of the ones that didn't make it.
Wes: All right, we got some free member boosts, including from Kmog.
Wes: I was thinking about if we didn't discover Nix OS, how you guys would still
Wes: be on Arch, and I would have remained on Debian.
Wes: With these new AI tools, we probably wouldn't even know how awesome Nix declarative
Wes: configs are, and the clankers would be maintaining the information or gasp, we use Ansible.
Chris: Or they'd be running amok on our arch systems. They'd be running amok.
Wes: Why do we keep breaking this?
Brent: Clankers run amok. I might actually be on Gen 2. Wouldn't that be strange?
Chris: Yeah, right.
Wes: When were you ever going to try?
Chris: How would he tease us like that? Why would you even bring that up?
Wes: You even know what stage 1 is?
Chris: Yeah. How many weeks was it Gen 2 week? I can't even right now with this. It's too soon.
Wes: It's been months if you add them all up.
Chris: It's too soon.
Wes: I know. I know this guy.
Chris: Jeez. Jared comes in with a free member boost. Thanks for doing the holiday
Chris: home lab special. I love seeing everyone's home labs. Yeah, that is the great part of it, isn't it?
Chris: We do too. It just, it makes us feel so darn good doing this show,
Chris: seeing these home labs from the glorious disasters all the way up to the real
Chris: baller ones and the sippers as well. All right, boys, should we wrap it up?
Chris: Let's wrap it up. Thank you, everybody, who did boost. Now, we did split them
Chris: across some shows, and so you may not have heard yours yet.
Chris: That may still be upcoming. But we had seven of you, StreamSats,
Chris: and at least we're giving to seven people credit this week. And collectively,
Chris: you stacked 88,305 Satoshis. Well done. Thank you very much.
Chris: Let's wrap it all up. And, of course, this isn't a full report,
Chris: but we're still extremely grateful for what we got this week, 106,539 Satoshis.
Chris: Very good.
Wes: It keeps the connection to the audience alive we get updates you ask questions.
Chris: It might be our favorite segment of the show it's like.
Wes: You're not supposed to say.
Chris: That it's unplanned and we get this where we get some of the best feedback and
Chris: back and forth and all of that and they usually you know it's sort of a circular
Chris: thing where we kind of build relationships with people in a bit or at least a little bit,
Chris: we love it we love our members and we love all of it because it's been a huge
Chris: part of the show for 2026 it has been the defining thing that made the show,
Chris: and so it's just something we absolutely have to call out thank you everybody
Chris: you all earned yourself a round of applause if you shared the show or anything like that,
Chris: maybe you were off board got back on board we really like that too I'll mention
Chris: too before we wrap up if you'd like to send us a pic this year of course a boost
Chris: boost.jupiterbroadcasting.com is a great way to do it but you can also go to
Chris: linuxunplugged.com slash contact you can always send it on that contact.
Wes: Page still time to you know boost in your predictions for the new year too if you want.
Chris: That's true that's oh man we should have been saying that We should have been
Chris: saying that the whole time.
Wes: Pretend we were saying it the whole time.
Chris: Darn it. We'll have to remember to say that on episode 700, even though we're
Chris: going to be all wrapped up and everything. But that is next week.
Chris: So do make it a Tuesday on a Sunday. Join us 10 p.m. Pacific,
Chris: 1 p.m. Eastern for a very special Linux Unplugged.
Chris: It is exciting to get to say that again, and we will be live and with bells on.
Chris: If you want more show, remember our Luplug gets together when we're live as
Chris: well. There's the Matrix chat room you can join, and of course, the bootleg.
Chris: We also have links to everything we talk about on our website at linuxunplugged.com
Chris: and jupiterbroadcasting.com. So if you heard us say something,
Chris: or if you want to check the transcript, we got a new feature form on the JB website.
Wes: Yeah, you can just search it. that you can just search and when you look at
Wes: an individual episode it also has the transcripts right there.
Chris: Right there. Of course we put that in the RSS feed for you as well.
Chris: Just that way it's a little bit more extra useful for you. Thank you so much
Chris: for joining us on this week's episode. See you right back here next Sunday.
