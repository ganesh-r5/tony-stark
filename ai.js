function rotateBackground() {
    const images = [
        "images/zara.png",
        "images/lv.png",
        "images/balenciaga.png",
        "images/nike.png",
        "images/adidas.png"
    ];

    let index = 0;

    setInterval(() => {
        document.querySelector(".background")
        .style.backgroundImage = `url(${images[index]})`;

        index = (index + 1) % images.length;
    }, 3000);
}
