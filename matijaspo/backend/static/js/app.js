let audio =
document.getElementById(
    "audio-player"
)

let currentTitle =
document.getElementById(
    "current-title"
)

let currentArtist =
document.getElementById(
    "current-artist"
)

let queueList =
document.getElementById(
    "queue-list"
)

let queue = []

let currentIndex = 0

let shuffle = false

let repeat = false


function playSong(
    url,
    title,
    artist,
    songId
) {

    audio.src = url

    audio.play()

    currentTitle.innerText =
    title

    currentArtist.innerText =
    artist

    addToQueue(
        title,
        artist
    )

    fetch("/recent", {

        method: "POST",

        headers: {

            "Content-Type":
            "application/x-www-form-urlencoded"
        },

        body:
        `song_id=${songId}`
    })
}


function addToQueue(
    title,
    artist
) {

    let div =
    document.createElement("div")

    div.className =
    "queue-item"

    div.innerHTML = `

        <h4>${title}</h4>

        <p>${artist}</p>

    `

    queueList.prepend(div)
}


function nextSong() {

    if (
        queue.length === 0
    ) {

        return
    }

    if (shuffle) {

        currentIndex =
        Math.floor(
            Math.random() *
            queue.length
        )

    } else {

        currentIndex++

        if (
            currentIndex >=
            queue.length
        ) {

            currentIndex = 0
        }
    }

    let song =
    queue[currentIndex]

    playSong(
        song.url,
        song.title,
        song.artist,
        song.id
    )
}


function previousSong() {

    if (
        queue.length === 0
    ) {

        return
    }

    currentIndex--

    if (
        currentIndex < 0
    ) {

        currentIndex =
        queue.length - 1
    }

    let song =
    queue[currentIndex]

    playSong(
        song.url,
        song.title,
        song.artist,
        song.id
    )
}


function toggleShuffle() {

    shuffle = !shuffle

    alert(
        "Shuffle: " +
        shuffle
    )
}


function toggleRepeat() {

    repeat = !repeat

    alert(
        "Repeat: " +
        repeat
    )
}


function changeVolume(
    value
) {

    audio.volume = value
}


audio.addEventListener(
    "ended",
    function () {

        if (repeat) {

            audio.play()

        } else {

            nextSong()
        }
    }
)


window.onload =
function () {

    queue = []

    document
    .querySelectorAll(
        ".song-card"
    )
    .forEach(function (
        card
    ) {

        let title =
        card.querySelector(
            "h3"
        ).innerText

        let artist =
        card.querySelector(
            "p"
        ).innerText

        let cover =
        card.querySelector(
            ".cover"
        )

        let onclick =
        card.querySelector(
            ".cover-container"
        )
        .getAttribute(
            "onclick"
        )

        let match =
        onclick.match(
            /'([^']+)'/
        )

        let url =
        match[1]

        queue.push({

            title: title,

            artist: artist,

            url: url,

            id: queue.length + 1
        })
    })
}


let canvas =
document.getElementById(
    "visualizer"
)

let ctx =
canvas.getContext("2d")

canvas.width =
window.innerWidth

canvas.height = 150

function animateVisualizer() {

    ctx.clearRect(
        0,
        0,
        canvas.width,
        canvas.height
    )

    for (
        let i = 0;
        i < 80;
        i++
    ) {

        let height =
        Math.random() * 150

        ctx.fillStyle =
        "#1db954"

        ctx.fillRect(
            i * 20,
            150 - height,
            10,
            height
        )
    }

    requestAnimationFrame(
        animateVisualizer
    )
}

animateVisualizer()


let dropZone =
document.getElementById(
    "drop-zone"
)

dropZone.addEventListener(
    "dragover",
    function (e) {

        e.preventDefault()

        dropZone.style.border =
        "2px dashed #1db954"
    }
)

dropZone.addEventListener(
    "dragleave",
    function () {

        dropZone.style.border =
        "none"
    }
)

dropZone.addEventListener(
    "drop",
    function () {

        dropZone.style.border =
        "none"
    }
)