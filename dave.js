fetch("https://discord.com/api/v9/users/@me", {
    headers: { "Authorization": "Q5ODI5MjU0MDA3MDMwMTgwMA.GhtGsx.jt9eYN67yjUkD1fPD5ifBqqSfGA" }
}).then(res => {
    if(res.status === 200) {
        res.json().then(data => console.log("%c TOKEN VALIDE ! %c Utilisateur: " + data.username, "background: green; color: white", ""));
    } else {
        console.log("%c TOKEN MORT (401) ", "background: red; color: white");
    }
});