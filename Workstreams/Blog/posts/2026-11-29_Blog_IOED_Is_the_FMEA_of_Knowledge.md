---
Contributed By: Marc Dugas
Last Updated: 2026-11-30
Document Type: Blog Post
doc_type: record
Status: Published
agent_grounding: false
title: "The illusion of explanatory depth is the FMEA of knowledge"
category: Systems
date: 2026-11-29
summary: "I built an IOED bot because I cannot tell, from the feeling of understanding, whether I actually have the mechanism or only the story. Writing it down is the detection step."
AI-Assisted: yes
---

I can walk a manufacturing system for years and still be one honest question away from finding out I only knew the name of the thing. The question is not "do you know what this does?" I do. The question is "how does it actually produce that result, step by step?"

That gap has a name. In 2002, Rozenblit and Keil called it the illusion of explanatory depth. People rate their understanding of a mechanism as high. Then they try to explain the causal chain. Then they rate themselves again, and the number usually falls. The drop is not an insult. It is a measurement. You knew *that* it works. You knew less about *how*.

I use the same move on myself, on purpose. I also built a small bot to run it with me. I think of the whole process as the FMEA of knowledge.

## What I am actually afraid of

Two different failures look the same from the inside.

One is the illusion. I have a smooth story, and I have already used it. I have taught it, or I have leaned on it to choose a tool, a control, or a document. Then someone asks how that step actually produces the result, and I skip. I say the controller handles it, or the gauge says so, and I cannot say how. The function was claimed. The cause is missing. That is the failure mode. The effect comes later: a bad decision, a lesson that will not travel, or a design that only works as a story.

The other is self-doubt. I can walk the chain. I have done the work. I still feel as if I might be shallow. If I never write the explanation down, I cannot tell that feeling from a real hole. I hold back a mechanism the room needs, or I hesitate over a design that is already sound. The failure mode is treating doubt as evidence. The effect is not a wrong design. The effect is a right one that never gets written, taught, or reused.

The feeling does not tell me which failure I have. The explanation does.

## The FMEA, applied to what I think I know

A process FMEA starts from a function, then asks how that function fails, what the effect is, and how we would detect it before the part ships. I run the same questions on a claim of understanding.

The function is: I can explain how this produces that. Not the slogan. The links.

The failure mode is a missing link, a jump, or a label standing in for a mechanism. "It torques the bolt" is a label. How the reading becomes clamp load, and what else the reading contains, is the mechanism. If I cannot write the next step, the function was not met.

The effect depends on what I was about to do with the story. Teach it, and I pass the illusion on. Automate it, and I automate the skip. Decide from it, and the decision rests on a step nobody can inspect.

Detection is the write-down. I rate how well I understand the *how*, before I explain. I write the chain. I rate again. A drop means I found the gap while it was still cheap. No drop, and a chain that actually connects, means the doubt was doubt. I needed the confirmation. Both results are a pass of the test. Only one of them is a pass of the knowledge.

Prevention is the same as detection, done earlier. I do not ship the explanation, the spec, or the automation until the chain exists on a page. Writing is not a side effect of knowing. Writing is how I find out.

## Why the bot exists

I will not reliably do this to myself in the moment I feel fluent. Fluency is the mask. A bot that asks for the mechanism, refuses the reasons and the slogans, and keeps the missing links in a separate list will outlast my mood. It does not grade me. It does not get to declare the mechanism true. I still have to confirm what is real. What it does is make the attempt happen, and keep the gaps where I can see them.

I built it because I am aware of the shortcoming. Familiarity is not depth. Years around a system make the illusion more comfortable, not less. I also built it because I do not want to treat every tremor of doubt as proof that I do not know. Some of those tremors are honesty. Some of them are just noise. The page is how I sort them.

## Why I write so much of it down

A prolific pile of documents looks, from the outside, like a preference for paperwork. It is not. An unwritten understanding cannot be failed on purpose. Nobody, including the next version of me, can point at the step that is missing. An agent cannot retrieve it. A colleague cannot challenge it. The illusion stays private and therefore safe.

A document is the FMEA record of that knowledge. If the page stalls, the stall is the finding. If the page holds, I have something better than confidence. I have a chain someone else can test. That is the whole reason I would rather write the mechanism badly, in the open, than carry a smooth story that has never been asked how it works.

I would rather find the gap on the page than on the floor. And when the page shows me I did know, I want that written down too, so the doubt does not get to rerun the same test forever.
