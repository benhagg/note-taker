# Transcript

said, okay, what are your assets you need to protect?  They couldn't tell me.  And most of the organizations  that have a really strong security backbone  that's too great, this is where they start.  It all comes back to here are the list of my assets  and the risks to those assets.  Now there are frameworks we could spend semesters on  to teach you how to run this at a big Fortune 500 company.  And you can get a job part of a team that does this  full-time 365 days a year.  I'm gonna show you a simpler version  that you can use in the smallest of small startups  but also can work and is working  in some large organizations.  It's sort of these large frameworks simplified.  And you do it in something like Excel or a table and word.  I like Excel because we actually calculate some numbers.  And here it is, one side,  we'll go through the side of the definitions  on the next slide for your notes.  I'll put these slides online after Wednesday's plastering  due to some additional competitions will be on Wednesday.  So you make a table with these nine columns.  And then we're gonna have a lot of rows.  The first column is assets.  Assets refer to what are those things  that pose a risk to our organization?  We're actually gonna think beyond just cybersecurity risk.  We're gonna think about a bunch of different risks.  For example, an asset might be our computers.  It might and is always our employees.  And what if employees get sick?  Or we lose key employees.  It might be physical buildings we own.  It might be our brand.  We're gonna go, it might be a database that lives online  or a website.  We're gonna go through and list all of our assets we own  in the company that play an important part.  It's amazing how many organizations  who struggle with security don't do this one simple step.  Next, we are going to say what is the severity  of losing it to our business if we lose that asset?  Typically this is done relative to each other.  I like a scale from one to five.  Some companies do a one to 10.  Some will actually put costs behind it  and say if we lose this server,  it's gonna cost us $100,000 per day.  That is fine too.  So whether you're doing a cost basis or a relative ranking,  it will help you determine what's important.  For this class period,  we are going to do a relative ranking in our example.  So I'm thinking of our class.  Assets we have, we have our computers.  We have our lab.  We have the help of all of us.  If we get sick, it's really hard for me to come up and teach.  Maybe if I view our personal health  as the most important thing of five,  maybe the computer is a three.  It would put us down a few days,  but we can get a replacement and everything's online.  So we have back of subsets.  So I'll put a three.  Now I'll go through for each of my assets  and I will rank that from one to five  of how severe it would be if I lose that asset.  Next, I'm going to identify threats to those assets.  And I might have my computer and I might copy,  computer three, I might copy that across some of rows.  Because there might be several different threats.  One might be malware.  That might be a threat.  I'll put that on.  One might be that my water bottle tips over  and short circuits my keyboard and my laptop and it breaks.  That might be one.  Another one might be that of the laptop.  This is where the frameworks become particularly helpful.  And not the frameworks itself,  but scanning to the end and look at the appendices.  You look at the appendices and it helps you identify  all sorts of risks, things you wouldn't necessarily think  about.  So you really get a thorough idea  of where your assets are and the risks of those assets are.  Yes.  I just had a quick question about threats.  I had to do this for a company or try to do it.  And I had a really hard time thinking of threats.  I know you mentioned the end of season, these frameworks.  But to me, there's like an infinite amount of possibilities  that could happen to something.  So how do you identify threats  when you don't even know what threats is?  And so, I think there's two things.  That's a great question, questions.  How do you identify threats?  You don't know what the threats are  and there could be an infinite number of threats.  The key is to identify known, it's unknown,  it's hard to do it, known and important threats.  Their frameworks actually are very helpful for that.  They have people who have sat down  conceptually thought about the broad areas  of conceptual threats.  And if you can check off those areas in the frameworks,  you're gonna be pretty good.  Now, the other way, that's the most thorough way  I can think of doing it.  Another way is to sit down with your team  and to brainstorm it.  It's not brainstorm threats.  It's not gonna be as thorough  and you might have some that are more or less meaningful on it.  So I do reference the appendices in these things.  And they're more taxonomies of threats.  So they feel comprehensive.  Now, this is a living document and new threats might come up  or for example, you might have system downtime  and you're like, ah, we didn't even think about that.  Then you add it on.  Good question.  Next, now we have threats and assets.  We're gonna say what's the likelihood of this threat happening?  Maybe, I like to be likelihood from zero to one.  Number one is it's absolutely gonna happen.  Zero is it's never gonna happen.  In this case, point one, there's a 10% chance  of this happening.  Now my water bottle falls down and spills into my computer.  Now we'll do that for each of them.  We know these exactly, sometimes not.  I don't know the likelihood of water bottles falling over  except through personal experience.  But sometimes we do know.  For example, most services you use on AWS  have an uptime statistic that's historically calculated  that they stick to where they give you refunds  on their money or payment.  They have tables on it.  I can go see what's the likelihood of my database going down?  Well, maybe I don't have those numbers  to commit it to memory,  but let's say it's 99.9% uptime.  So my likelihood of it happening is 1%  or in decimal format point zero, zero, one.  That's what I would put in here.  Make sense?  Next, I'm going to identify controls  to get rid of these threats, to alleviate these threats.  For example,  a second, we'll push it up here, over here.  For example, if the threat of spilling a water bottle  is a point one, I have some type of lid on it, right?  So that's open, it's closed.  That's a control I've implemented.  I may have some threats where I have no controls  in place for it, right?  Some threats I will have controls in place for it.  Next, I'm going to say this one we call vulnerability  and most assessments it's called vulnerability.  I actually like to think about  one minus the effectiveness of a control.  So if I have a lid on this,  what's the effectiveness we're going to have?  Well, let's say if it's 100% effective,  I would put I'm 0% vulnerable,  which is one minus one, 100% effectiveness, right?  If it's 50% effective, right?  I'm still 50% vulnerable.  And I will go through and I'll estimate how vulnerable I am  after that control is in place.  That's the right information,  everything else is calculated.  Any questions up to this point?  Next, two calculated fill versus probability ranking,  which is the likelihood of this happening  times by how vulnerable I am to it.  So in this case, it happens 0.1, 10% of the five  and 50% vulnerable to it.  When it does happen,  that gives me a probability ranking of 0.05  or 5% going on a mission.  And finally, I'm going to calculate my risk,  which is the new probability ranking  just calculated times by my severity.  This gives me a way to rank how my risks,  what are the things I should mitigate the most?  Now I'm going to have a whole table of these.  I should, if during your activity,  I'll pull up an example of when we ran at my company.  Things that have the highest risk numbers  are the things that are probably most important for me  to put more controls in place  to decrease the probability ranking.  For example, let's say I use Relational Database Service,  RDS and AWS,  and it's uptime is 99% downpined 0.1%.  How can, if that's a big risk,  because the severity of that is really high,  how can I mitigate that?  Well, I can have high backups,  replications across multiple availability zones,  then all of a sudden that number drops drastically.  There will be some threats slash assets  that you say we are not mitigating right now.  And that's okay, but you're intentionally doing that.  Okay, any other questions about that?  That's where we will end our discussion on risk assessments.  We'll try to come back to it later as well,  because it is important to understand.  So some definitions in it.  The slides too, I'll put these online when you say.  No questions, let's form some teams.  Yes, these slides I'll put online on Wednesday  and they will be on schedule, the schedule.

# Summary

**Asset Identification**
- List all assets that pose a risk to the organization (beyond just cybersecurity) such as computers, employees, buildings, brand, databases, websites

**Severity Ranking**
- Determine the severity of losing each asset relative to others (e.g., 1-5 scale or cost basis)

**Threat Identification**
- Identify known and important threats to assets, using frameworks or team brainstorming sessions

**Likelihood Ranking**
- Estimate the likelihood of each threat happening on a scale of zero to one (0% never, 100% absolutely)

**Control Identification**
- Identify controls that can alleviate threats (e.g., implementing a lid on a water bottle to prevent spills)

**Vulnerability Assessment**
- Evaluate the effectiveness of each control and calculate vulnerability as 1 minus the effectiveness

**Probability Ranking**
- Calculate the probability ranking by multiplying likelihood and vulnerability

**Risk Assessment**
- Determine risk by multiplying probability ranking and severity

**Risk Mitigation**
- Prioritize mitigation efforts for assets with the highest calculated risks, adjust controls as necessary to lower risks

# Notes

**Class Notes: Asset Risk Management**

1. **Asset Identification**
   - List all assets that could potentially pose a risk to the organization, including but not limited to computers, employees, buildings, brand, databases, websites, and intellectual properties.
   - Example: A company's brand, customer data (database), and physical office building are key assets.

2. **Severity Ranking**
   - Assign a severity ranking to each asset based on the potential impact if it were lost or compromised. This could be a 1-5 scale or cost basis.
   - Example: A loss of customer data (severity 5) would have a higher impact than a loss of office equipment (severity 2).

3. **Threat Identification**
   - Identify known and important threats to each asset using frameworks, team brainstorming sessions, or industry reports.
   - Example: Threats to customer data might include hacking, data breaches, or employee negligence.

4. **Likelihood Ranking**
   - Estimate the likelihood of each threat happening on a scale of zero to one (0% never, 100% absolutely).
   - Example: The likelihood of a data breach might be estimated at 0.2 if historical data suggests that such incidents occur every fifth year.

5. **Control Identification**
   - Identify controls that can alleviate threats. These are actions or systems put in place to reduce risk.
   - Example: Implementing encryption, multi-factor authentication, and regular employee training to prevent data breaches.

6. **Vulnerability Assessment**
   - Evaluate the effectiveness of each control and calculate vulnerability as 1 minus the effectiveness (1 being fully vulnerable, 0 being completely secure).
   - Example: If encryption is effective 80% of the time, the vulnerability would be calculated as 1 - 0.8 = 0.2.

7. **Probability Ranking**
   - Calculate the probability ranking by multiplying likelihood and vulnerability (probability x vulnerability).
   - Example: If the likelihood of a data breach is 0.2 and the vulnerability is 0.2, the probability ranking would be 0.2 * 0.2 = 0.04.

8. **Risk Assessment**
   - Determine risk by multiplying probability ranking and severity (probability ranking x severity).
   - Example: If the probability ranking is 0.04 and customer data has a severity of 5, the calculated risk would be 0.04 * 5 = 0.2.

9. **Risk Mitigation**
   - Prioritize mitigation efforts for assets with the highest calculated risks. Adjust controls as necessary to lower risks.
   - Example: If customer data has a high calculated risk, prioritize improving encryption, increasing employee training, and implementing additional security measures.
