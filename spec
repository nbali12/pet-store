Thank you for your interest in the Forward Deployed Engineer role. Below are the details for the technical exercise.
FORMAT
Build time: 40 minutes
Walkthrough: 20 minutes, where you'll demo your work and talk through your decisions
API
Base URL: https://petstore.swagger.io/v2
Swagger spec: https://petstore.swagger.io/v2/swagger.json
CUSTOMER BRIEF
"I run a small pet shop. Every morning my staff need to see what's in stock, add new pets that arrived, and place orders for customers. Today they use the Swagger page, and they hate it. Build them something simple they can actually use."
MUST-HAVE (MVP)
Inventory summary: show counts for each status using GET /store/inventory.
Pet list: filter by status (available, pending, sold) using GET /pet/findByStatus. Show ID, name, category, and status.
Pet detail: look up one pet using GET /pet/{petId}, with a clear "not found" state.
Add pet: a form that posts to POST /pet, with name required and status defaulting to "available".
Place order: order an available pet using POST /store/order, then show the order confirmation.
NICE-TO-HAVE
Mark a pet as sold or edit it (PUT /pet)
Delete a pet (DELETE /pet/{petId})
Search or paginate the list
Basic tests
GUIDELINES
Use any language, framework, or approach you're comfortable with (a UI, a CLI, or a thin backend are all fine).
AI tools are allowed, but be ready to explain every part of your code.
Include a short README with steps to run it and any assumptions you made.
Feel free to ask clarifying questions, just as you would with a real customer.
We look forward to seeing what you build. Please reach out if you have any questions before the session.
