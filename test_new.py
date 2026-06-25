from google import genai

client = genai.Client(
    api_key="AQ.Ab8RN6LbMInp9bUggxCAXRaoSCLyAsgacsHVZPgmRWiKWLVzUg"
)

try:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="Halo siapa kamu?"
    )

    print(response.text)

except Exception as e:
    print("ERROR:")
    print(e)