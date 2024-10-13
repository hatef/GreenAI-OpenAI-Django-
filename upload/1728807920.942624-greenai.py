oai = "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"
import sys
from openai import OpenAI
from lggr import save_log
client = OpenAI(api_key=oai)
systemargs= sys.argv

filename = systemargs[1]

with open(str(filename)) as file:
    code  = file.read()


response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role":"system","content":"I am a sustainability expert who writes concisely"},
        {"role":"user","content":"analyze the following code from sustainability perspective as tabular, suggest improvements as tabular in html format and <link rel='stylesheet' href='styles.css'>, use Sustainability Evaluation as title of the page in the header do not include the original code: {0}".format(code)}
    ],
    temperature=1
)

html = response.choices[0].message.content.replace("```html","").replace("```","")

save_log(html)

with open("green_analysis.html", 'w') as file1:
    file1.write(html)

print("Successful! You may find the results of the analysis in the green_analysis.html")
