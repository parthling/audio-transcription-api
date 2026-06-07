Q1: What's the URL path for your endpoint?
Ans: /v1/transcribe
Justification: versioning from day one is important and transcribe is approariate

Q2: What HTTP method?
Ans: POST to give the voice file to the api, and GET to get the transcription back from the api

Q3: What does the request body look like?
upload audio file and process that in the ap to get json file back of the transcription

Q4: What does a SUCCESS response look like?

4a: Pick a status code — 200 OK, 201 Created, or 202 Accepted? Justify.

client(A) to server(B):

server(B) to api(C):

4xx series: client error; 2 places, one at A and one at B
5xx series: server error; 2 places, one at B and one at C

ill have to use most of the 4xx and 5xx codes and it will probably be an if else ladder checking if any of the erros are true and working around them

2xx : every part of the process, like if api could transcribe, or if server returned the transcription successfully, stuff like that

200 OK 
202 Accepted ; can this replace the need for the 1xx codes?
204 No Content ; will be be approriate for an audio file with no voice
206 Partial Content ; how can i use this? will i need it?

1xx: at B and C, returning how much of the process is done (is this actually a thing? can we implement it?); but yea if its still working; can show a loading page or smn

3xx: i can use it for not modified (304): using a cache copy for something that i have already transcribed (but how long will this cache be stored for and how will it be stored)

4b: Design the JSON response body. Write out an example. Some choices:

{
  "data": {
    "text": "Hello, this is the transcribed audio content.",
    "filename": "interview-2026-05-20.mp3", // based on user given name
    "fileid": 1 // depending on serial number of file, worked according to what file and when
    "language": "en",
    "duration_seconds": 142.7,
    "confidence": 0.94
  },
  "meta": {
    "request_id": "req_8f2a1c9d",
    "processed_at": "2026-05-20T14:32:11Z",
    "model_version": "transcribe-v3"
  }
}