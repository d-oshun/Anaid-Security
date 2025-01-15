const url = 'https://ai-api-textgen.p.rapidapi.com/completions';
const options = {
	method: 'POST',
	headers: {
		'x-rapidapi-key': 'f2abc84e44msh324df4b14680c6ap142339jsn109593e5abf5',
		'x-rapidapi-host': 'ai-api-textgen.p.rapidapi.com',
		'Content-Type': 'application/json'
	},
	body: {
		init_character: 'you like rap music',
		user_name: 'Kile',
		character_name: 'Sahra',
		text: 'What kind of music do u prefer?'
	}
};

try {
	const response = await fetch(url, options);
	const result = await response.text();
	console.log(result);
} catch (error) {
	console.error(error);
}