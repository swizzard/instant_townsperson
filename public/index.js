class VillagerGenerator {
    constructor(names) {
        this.names = names;
        console.log(`${this.names['men'].length} men's names, ${this.names['women'].length} women's names, ${this.names['last'].length} last names`);
    }
    genVillager() {
        const r = Math.random();
        const [suit, value] = this._randSuitValue(r);
        return this.toVillager(suit, value);
    }
    genVillagers(count) {
        const villagers = [];
        for (let i = 0; i < count; i++) {
            villagers.push(this.genVillager());
        }
        return villagers;
    }
    static async loadNames(pth) {
        const resp = await fetch(pth);
        const names = await resp.json();
        return new VillagerGenerator(names);
    }
    _mulRem(v, mul, rem) {
        const raw = v * mul;
        return [Math.floor(raw), Math.floor((raw % 1) * rem)]
    }
    _randSuitValue(v) {
        return this._mulRem(v, 4, 13)
    }
    toVillager(n_suit, n_value) {
        let age, description, dsc, gender, name, sphere;
        switch (n_suit) {
            case 0:
                sphere = 'out of town (agricultural)';
                break;
            case 1:
                sphere = 'in town (commerce/construction)';
                break;
            case 2:
                sphere = 'in town (interpersonal)';
                break;
            case 3:
                sphere = 'out of town (non-agricultural/other)';
                break;
            default:
                throw new Exception('bad suit');
        }
        switch (n_value) {
            case 0:
                age = 'young';
                gender = 'woman';
                break;
            case 1:
                age = 'young';
                gender = 'man';
                break;
            case 2:
                age = 'teen';
                gender = 'woman';
                break;
            case 3:
                age = 'teen';
                gender = 'man';
                break;
            case 4:
                age = 'early 20s'
                gender = 'woman';
                break;
            case 5:
                age = 'early 20s';
                gender = 'man';
                break;
            case 6:
                age = 'late 20s';
                gender = 'woman';
                break;
            case 7:
                age = 'late 20s';
                gender = 'man';
                break;
            case 8:
                age = '30s'
                gender = 'woman';
                break;
            case 9:
                age = '30s';
                gender = 'man';
                break;
            case 10:
                age = '40s or older';
                gender = 'woman';
                break;
            case 11:
                age = '40s or older';
                gender = 'man';
                break;
            case 12:
                age = 'other';
                gender = 'other';
                break;
        }
        if (age === 'other') {
                dsc = 'a mysterious person of uncertain age';
        } else if (age === 'young') {
            dsc = `a young ${gender === 'woman' ? 'girl' : 'boy'}`;
        } else if (age === 'teen') {
            dsc = `a teen ${gender === 'woman' ? 'girl' : 'boy'}`;
        } else {
            dsc = `a ${gender} in ${gender === 'woman' ? 'her': 'his'} ${age}`;
        };
        name = this.genName(gender);
        description = `${dsc}, from ${sphere}`;
        return {age, description, gender, name, sphere};
    }

    genName(gender) {
        const selectFrom = (arr) => arr[Math.floor(Math.random() * arr.length)];
        const last = selectFrom(this.names['last']);
        let first;
        switch (gender) {
            case 'man':
                first = selectFrom(this.names['men']);
                break;
            case 'woman':
                first = selectFrom(this.names['women']);
                break;
            default:
                first = Math.random() > 0.5 ? selectFrom(this.names['men']) : selectFrom(this.names['women']);
        };
        return `${first} ${last}`;
    }
}

async function main(_e) {
    const vg = await VillagerGenerator.loadNames('./names.json');

    const $count = document.getElementById("num-villagers");
    const $generateButton = document.getElementById("generate");
    const $clearButton = document.getElementById("clear");
    const $resultsDiv = document.getElementById("results");

    $generateButton.onclick = generate;
    $clearButton.onclick = clear;

    function clear() {
        document.querySelectorAll('details.villager').forEach((el) => el.remove());
    }

    function generate() {
        console.log('generate');
        const n = parseInt($count.value);
        const villagers = vg.genVillagers(n);
        for (const v of villagers) {
            const $vel = villagerDetails(v);
            $resultsDiv.appendChild($vel);
        }
    }
}

function villagerDetails({age, description, gender, name, sphere}) {
    const $tpl = document.getElementById('villager');
    const clone = document.importNode($tpl.content, true);
    clone.querySelector('summary').textContent = name;
    clone.querySelector('span.v-description').textContent = description;
    clone.querySelector('span.v-sphere').textContent = sphere;
    clone.querySelector('span.v-age').textContent = age;
    clone.querySelector('span.v-gender').textContent = gender;
    console.log(`clone ${clone}`);
    return clone;
}



window.onload = (_e) => main().then(() => console.log('ok'));
