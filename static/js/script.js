
document.addEventListener("DOMContentLoaded", function () {

    // MOBILE NAVIGATION
    const menuToggle = document.getElementById("menuToggle");
    const navLinks = document.getElementById("navLinks");

    menuToggle.addEventListener("click", function () {
        navLinks.classList.toggle("active");

        const isOpen = navLinks.classList.contains("active");
        menuToggle.setAttribute("aria-expanded", isOpen);
        menuToggle.textContent = isOpen ? "✕" : "☰";
    });

    // CLOSE MENU AFTER CLICKING A LINK
    document.querySelectorAll(".nav-links a").forEach(function (link) {
        link.addEventListener("click", function () {
            navLinks.classList.remove("active");
            menuToggle.textContent = "☰";
            menuToggle.setAttribute("aria-expanded", "false");
        });
    });

    // AUTOMATIC FOOTER YEAR
    const year = document.getElementById("year");

    if (year) {
        year.textContent = new Date().getFullYear();
    }

    // SCROLL REVEAL ANIMATIONS
    const sections = document.querySelectorAll(
        ".skill-card, .project-card, .experience-card, .education-card, .certification-card, .contact-card"
    );

    if ("IntersectionObserver" in window) {
        const observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    entry.target.classList.add("show");
                    observer.unobserve(entry.target);
                }
            });
        }, {
            threshold: 0.12
        });

        sections.forEach(function (section) {
            section.classList.add("reveal");
            observer.observe(section);
        });
    }

    // SCROLL PROGRESS
    window.addEventListener("scroll", function () {
        const totalHeight =
            document.documentElement.scrollHeight - window.innerHeight;

        const progress = totalHeight > 0
            ? (window.scrollY / totalHeight) * 100
            : 0;

        document.body.style.setProperty(
            "--scroll-progress",
            progress + "%"
        );
    });

});
