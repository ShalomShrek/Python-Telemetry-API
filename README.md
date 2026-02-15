To run api enter "python -m uvicorn main:app --port 8000 --reload" in integrated terminal in the backend folder.
To run frontend enter "npm run dev" in integrated terminal in frontend/my-react-app folder.

Dashboard currently only displays data, with no way to post to api. Use of API testing software such as Postman is recommended. Can be implemented later if required.

Dashboard displays any alerts for missing telemetry as well as all posted telemtery enteries made to the database.
Enteries made to the telemetry database will cause alerts to be made according to the schedule property. (E.g. */1 * * * * means a new entry should be reveived every minute or less, otherwise an alert will trigger)
