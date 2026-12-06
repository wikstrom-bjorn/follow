# Intake – question battery before scenario generation

Each answer carries its status, the same split the workshop uses:

- **DOK** – documented (exists in a source: document, contract, code, measurement)
- **TEAM** – the team's claim or belief, without documentation
- **OKÄNT** (unknown) – nobody knows or nothing has been tried

The goal is not complete answers. The goal is to make ignorance visible before it becomes a surprise.

## 1. Product and purpose
- What does the product do, in one sentence?
- Which version is reviewed, and what is new compared to the previous one?
- What benefit is intended, and for whom is it counted?
- How is the work done today without the product? (If the answer is "it isn't" – why is it needed now?)

## 2. Users and affected people
- Who uses the product daily?
- Who approves or pays?
- Who is affected without using it themselves? (relatives, customers, citizens, employees)
- Who cannot say no to being used? (children, clients, residents, workers)
- Who loses something if the product succeeds?

## 3. Data
- What data is processed? Which is personal, sensitive or secret?
- Where is it stored, for how long, and who can access it?
- Is the model trained on user data? Can that be opted out of?
- What happens to the data when a customer leaves?

## 4. Deployment
- Local, own server, AWS or another cloud service? Why that one?
- Who operates, updates and debugs it?
- What happens if the provider changes price, model or terms?
- Cost per use or per user?

## 5. Dependencies
- Which models, APIs and providers are required?
- What happens if they disappear, get more expensive or change behaviour?
- Is there a fallback, and is it documented – or only assumed?

## 6. Human in the loop
- Who approves output before it has consequences?
- Who can stop the system, and how?
- What happens when nobody reviews – does the system go quiet or keep going?
- Who is responsible when it goes wrong?

## 7. Failure and recovery
- What is the last known good state, and how is it restored?
- Are the actions reversible? Which are irreversible?
- How is a failure detected – by the system, by a user, or first by someone affected?
- What is said to those affected, and by whom?

## 8. Responsibility and rules
- Which role is the accountable decision owner?
- Do GDPR, the AI Act or sector rules apply? Who has assessed that?
- Which agreements and terms apply to the model and its output?

## 9. Scale and long term
- What happens at ten and a hundred times more users?
- What happens in ten years – who owns and maintains it then?
- Which effects only appear after broadening?

## 10. Outside the system
- Who assumes the product works and stops checking themselves?
- What knowledge must remain in the organisation when the system is down?
- What is not measured today, and who benefits from it not being measured?
