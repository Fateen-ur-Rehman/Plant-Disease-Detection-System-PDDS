const dragOverlay = document.getElementById("dragOverlay");
const dragModal = document.getElementById("dragModal");
const dropZone = document.getElementById("dropZone");
const dropRipple = document.getElementById("dropRipple");
const imageInput = document.getElementById("imageInput");
const dropPrompt = document.getElementById("dropPrompt");
const previewBox = document.getElementById("previewBox");
const previewImage = document.getElementById("previewImage");
const fileNameLabel = document.getElementById("fileNameLabel");
const fileSizeLabel = document.getElementById("fileSizeLabel");
const changeFileBtn = document.getElementById("changeFileBtn");

const uploadForm = document.getElementById("uploadForm");
const analyzeBtn = document.getElementById("analyzeBtn");
const analyzeBtnText = document.getElementById("analyzeBtnText");
const errorState = document.getElementById("errorState");

const heroHeader = document.getElementById("heroHeader");
const uploadStage = document.getElementById("uploadStage");
const loadingStage = document.getElementById("loadingStage");
const reportStage = document.getElementById("reportStage");
const newScanNavBtn = document.getElementById("newScanNavBtn");

let selectedFile = null;
let dragDepth = 0;
let dragIconAnim = null;
let orbitAnims = [];
const hasAnime = typeof window.anime === "function";

/* -----------------------------------------------------------
   1. Clean Entrance Animations (Anime.js)
----------------------------------------------------------- */
function initPageAnimations() {
  const heroTitle = document.getElementById("heroTitle");
  if (heroTitle) {
    const words = heroTitle.textContent.trim().split(/\s+/);
    heroTitle.innerHTML = words.map((w) => `<span class="hero-word">${w}</span>`).join(" ");
  }

  if (!hasAnime) return;

  anime({
    targets: ".logo-stroke",
    strokeDashoffset: [anime.setDashoffset, 0],
    duration: 1000,
    delay: anime.stagger(160),
    easing: "easeInOutSine",
  });

  anime({
    targets: ".nav-pill",
    translateY: [-16, 0],
    opacity: [0, 1],
    duration: 600,
    easing: "easeOutExpo",
  });

  anime({
    targets: ".hero-word",
    translateY: [22, 0],
    opacity: [0, 1],
    duration: 700,
    delay: anime.stagger(55, { start: 80 }),
    easing: "easeOutExpo",
  });

  anime({
    targets: ".spotlight-card",
    translateY: [22, 0],
    opacity: [0, 1],
    duration: 700,
    delay: 220,
    easing: "easeOutExpo",
  });
}

/* -----------------------------------------------------------
   2. ChatGPT-Style Full-Window Drag & Drop Animation
----------------------------------------------------------- */
function openDragOverlay() {
  if (!dragOverlay.classList.contains("hidden")) return;
  dragOverlay.classList.remove("hidden");

  if (hasAnime) {
    anime({
      targets: dragOverlay,
      opacity: [0, 1],
      duration: 180,
      easing: "easeOutQuad",
    });
    anime({
      targets: dragModal,
      scale: [0.88, 1],
      translateY: [16, 0],
      opacity: [0, 1],
      duration: 360,
      easing: "easeOutElastic(1, 0.78)",
    });
    dragIconAnim = anime({
      targets: ".drag-icon",
      translateY: [-5, 4],
      duration: 650,
      direction: "alternate",
      easing: "easeInOutSine",
      loop: true,
    });
  }
}

function closeDragOverlay(wasDropped = false) {
  if (dragIconAnim) {
    dragIconAnim.pause();
    dragIconAnim = null;
  }
  if (dragOverlay.classList.contains("hidden")) return;

  if (!hasAnime) {
    dragOverlay.classList.add("hidden");
    return;
  }

  anime({
    targets: dragModal,
    scale: wasDropped ? 0.92 : 0.95,
    opacity: 0,
    duration: 160,
    easing: "easeInQuad",
  });
  anime({
    targets: dragOverlay,
    opacity: 0,
    duration: 180,
    easing: "easeInQuad",
    complete: () => {
      dragOverlay.classList.add("hidden");
      dragOverlay.style.opacity = "";
      dragModal.style.opacity = "";
      dragModal.style.transform = "";
    },
  });
}

function playDropRippleAndBounce() {
  if (!hasAnime) return;

  dropRipple.classList.remove("hidden");
  anime({
    targets: dropRipple,
    scale: [0.3, 6.5],
    opacity: [0.7, 0],
    duration: 650,
    easing: "easeOutExpo",
    complete: () => {
      dropRipple.classList.add("hidden");
      dropRipple.style.transform = "";
    },
  });

  anime({
    targets: dropZone,
    scale: [0.97, 1.015, 1],
    duration: 420,
    easing: "easeOutElastic(1, 0.75)",
  });
}

function isFileDrag(e) {
  return e.dataTransfer && Array.from(e.dataTransfer.types || []).includes("Files");
}

window.addEventListener("dragenter", (e) => {
  if (!isFileDrag(e)) return;
  e.preventDefault();
  dragDepth += 1;
  openDragOverlay();
});

window.addEventListener("dragover", (e) => {
  if (!isFileDrag(e)) return;
  e.preventDefault();
});

window.addEventListener("dragleave", (e) => {
  if (!isFileDrag(e)) return;
  dragDepth = Math.max(0, dragDepth - 1);
  if (dragDepth === 0) {
    closeDragOverlay(false);
  }
});

window.addEventListener("drop", (e) => {
  if (!isFileDrag(e)) return;
  e.preventDefault();
  dragDepth = 0;
  closeDragOverlay(true);

  if (e.dataTransfer.files && e.dataTransfer.files[0]) {
    const file = e.dataTransfer.files[0];
    // If dropped while viewing an old report, switch cleanly back to upload preview
    if (!reportStage.classList.contains("hidden")) {
      reportStage.classList.add("hidden");
      newScanNavBtn.classList.add("hidden");
      heroHeader.classList.remove("hidden");
      uploadStage.classList.remove("hidden");
    }
    showPreview(file, true);
  }
});

/* -----------------------------------------------------------
   3. File Picker & Preview
----------------------------------------------------------- */
function formatSize(bytes) {
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
}

function showPreview(file, fromDrop = false) {
  selectedFile = file;
  fileNameLabel.textContent = file.name;
  fileSizeLabel.textContent = formatSize(file.size);
  errorState.classList.add("hidden");

  const reader = new FileReader();
  reader.onload = (e) => {
    previewImage.src = e.target.result;
    dropPrompt.classList.add("hidden");
    previewBox.classList.remove("hidden");

    if (fromDrop) {
      playDropRippleAndBounce();
    }

    if (hasAnime) {
      anime({
        targets: previewImage,
        scale: fromDrop ? [1.14, 1] : [0.88, 1],
        translateY: fromDrop ? [-14, 0] : [8, 0],
        opacity: [0, 1],
        duration: 560,
        easing: "easeOutElastic(1, 0.72)",
      });
    }
  };
  reader.readAsDataURL(file);
}

dropZone.addEventListener("click", (e) => {
  if (e.target === changeFileBtn) return;
  imageInput.click();
});

changeFileBtn.addEventListener("click", (e) => {
  e.stopPropagation();
  imageInput.click();
});

dropZone.addEventListener("keydown", (e) => {
  if (e.key === "Enter" || e.key === " ") {
    e.preventDefault();
    imageInput.click();
  }
});

imageInput.addEventListener("change", () => {
  if (imageInput.files && imageInput.files[0]) {
    showPreview(imageInput.files[0], false);
  }
});

/* -----------------------------------------------------------
   4. Stage Transitions & Loading Orbit
----------------------------------------------------------- */
function resetToUploadStage() {
  selectedFile = null;
  imageInput.value = "";
  previewImage.src = "";
  previewBox.classList.add("hidden");
  dropPrompt.classList.remove("hidden");
  errorState.classList.add("hidden");

  reportStage.classList.add("hidden");
  loadingStage.classList.add("hidden");
  newScanNavBtn.classList.add("hidden");
  heroHeader.classList.remove("hidden");
  uploadStage.classList.remove("hidden");

  if (hasAnime) {
    anime({
      targets: [heroHeader, uploadStage],
      translateY: [16, 0],
      opacity: [0, 1],
      duration: 450,
      easing: "easeOutExpo",
    });
  }
}

newScanNavBtn.addEventListener("click", resetToUploadStage);

function setScanning(active) {
  analyzeBtn.disabled = active;
  analyzeBtnText.textContent = active ? "Inspecting..." : "Check Leaf Health";

  if (active) {
    errorState.classList.add("hidden");
    uploadStage.classList.add("hidden");
    heroHeader.classList.add("hidden");
    reportStage.classList.add("hidden");
    loadingStage.classList.remove("hidden");

    if (hasAnime) {
      orbitAnims.forEach((a) => a.pause());
      orbitAnims = [
        anime({ targets: ".o1", rotate: "1turn", duration: 1200, easing: "linear", loop: true }),
        anime({ targets: ".o2", rotate: "-1turn", duration: 950, easing: "linear", loop: true }),
      ];
    }
  } else {
    loadingStage.classList.add("hidden");
    orbitAnims.forEach((a) => a.pause());
    orbitAnims = [];
  }
}

function showUploadError(msg) {
  setScanning(false);
  heroHeader.classList.remove("hidden");
  uploadStage.classList.remove("hidden");
  errorState.textContent = msg;
  errorState.classList.remove("hidden");
  if (hasAnime) {
    anime({
      targets: errorState,
      translateX: [-8, 8, -5, 5, 0],
      duration: 340,
      easing: "easeOutSine",
    });
  }
}

/* -----------------------------------------------------------
   5. Sliding Tab Switcher
----------------------------------------------------------- */
const tabBtns = document.querySelectorAll(".tab-btn");
const tabIndicator = document.getElementById("tabIndicator");

function moveTabIndicator(btn, animate = true) {
  if (!btn || !tabIndicator) return;
  const x = btn.offsetLeft - 5;
  const w = btn.offsetWidth;
  if (animate && hasAnime) {
    anime({
      targets: tabIndicator,
      translateX: x,
      width: w,
      duration: 340,
      easing: "easeOutExpo",
    });
  } else {
    tabIndicator.style.transform = `translateX(${x}px)`;
    tabIndicator.style.width = `${w}px`;
  }
}

tabBtns.forEach((btn) => {
  btn.addEventListener("click", () => {
    const targetId = `tab-${btn.dataset.tab}`;
    tabBtns.forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    moveTabIndicator(btn, true);

    document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
    const panel = document.getElementById(targetId);
    panel.classList.add("active");

    if (hasAnime) {
      anime({
        targets: panel.querySelectorAll(".guide-overview, .guide-card, .guide-alert, .info-card"),
        translateY: [12, 0],
        opacity: [0, 1],
        duration: 380,
        delay: anime.stagger(55),
        easing: "easeOutExpo",
      });

      if (targetId === "tab-predictions") {
        panel.querySelectorAll(".pred-fill").forEach((bar) => {
          bar.style.width = "0%";
          anime({
            targets: bar,
            width: bar.dataset.width,
            duration: 600,
            easing: "easeOutExpo",
          });
        });
      }
    }
  });
});

/* -----------------------------------------------------------
   6. Render Diagnosis Report
----------------------------------------------------------- */
function renderChecklist(el, items, symbol) {
  el.innerHTML = "";
  (items || []).forEach((item) => {
    const li = document.createElement("li");
    li.className = "anim-read-item";
    const badge = document.createElement("span");
    badge.className = "check-dot";
    badge.textContent = symbol;
    const text = document.createElement("span");
    text.textContent = item;
    li.appendChild(badge);
    li.appendChild(text);
    el.appendChild(li);
  });
}

function renderActionSteps(el, items) {
  el.innerHTML = "";
  (items || []).forEach((item, idx) => {
    const li = document.createElement("li");
    li.className = "anim-read-item";
    const num = document.createElement("span");
    num.className = "step-num";
    num.textContent = String(idx + 1).padStart(2, "0");
    const text = document.createElement("span");
    text.textContent = item;
    li.appendChild(num);
    li.appendChild(text);
    el.appendChild(li);
  });
}

function renderPlainList(el, items) {
  el.innerHTML = "";
  (items || []).forEach((item) => {
    const li = document.createElement("li");
    li.textContent = item;
    el.appendChild(li);
  });
}

function animateNum(el, value) {
  if (!hasAnime) {
    el.textContent = `${value.toFixed(1)}%`;
    return;
  }
  const state = { v: 0 };
  anime({
    targets: state,
    v: value,
    duration: 900,
    easing: "easeOutExpo",
    update: () => {
      el.textContent = `${state.v.toFixed(1)}%`;
    },
    complete: () => {
      el.textContent = `${value.toFixed(1)}%`;
    },
  });
}

function renderReport(data) {
  setScanning(false);
  const pred = data.prediction;
  const adv = data.advice;

  document.getElementById("reportThumb").src = data.preview_url;
  document.getElementById("reportFilename").textContent = data.filename;

  const verdictTile = document.getElementById("verdictTile");
  const statusPill = document.getElementById("statusPill");
  verdictTile.classList.remove("healthy", "diseased");
  if (pred.is_healthy) {
    verdictTile.classList.add("healthy");
    statusPill.textContent = "HEALTHY PLANT";
  } else {
    verdictTile.classList.add("diseased");
    statusPill.textContent = "NOT HEALTHY · DISEASE";
  }

  document.getElementById("adviceSourcePill").textContent = adv.source;
  document.getElementById("resultHeadline").textContent = pred.headline;
  document.getElementById("resultSubline").textContent = pred.is_healthy
    ? `Detected healthy ${pred.plant} foliage with ${pred.confidence_pct}% confidence.`
    : `${pred.plant} leaf shows signs of ${pred.condition} (${pred.unhealthy_pct}% non-healthy likelihood).`;

  document.getElementById("plantName").textContent = pred.plant;
  document.getElementById("conditionName").textContent = pred.condition;
  document.getElementById("meterRatioText").textContent =
    `${pred.healthy_pct}% Healthy / ${pred.unhealthy_pct}% Non-Healthy`;

  document.getElementById("adviceExplanation").textContent = adv.explanation || "";
  renderChecklist(document.getElementById("adviceSymptoms"), adv.symptoms, "•");
  renderActionSteps(document.getElementById("adviceSolution"), adv.solution);
  renderChecklist(document.getElementById("adviceProtection"), adv.protection, "✓");
  renderPlainList(document.getElementById("adviceNotes"), adv.important_notes);

  const topList = document.getElementById("topPredictions");
  topList.innerHTML = "";
  pred.top_predictions.forEach((p, idx) => {
    const row = document.createElement("div");
    row.className = "pred-row";
    row.innerHTML = `
      <div class="pred-top">
        <span>${idx + 1}. ${p.display_name}</span>
        <strong>${p.probability_pct}%</strong>
      </div>
      <div class="pred-track">
        <div class="pred-fill" data-width="${p.probability_pct}%"></div>
      </div>
    `;
    topList.appendChild(row);
  });

  tabBtns.forEach((b) => b.classList.remove("active"));
  tabBtns[0].classList.add("active");
  document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
  document.getElementById("tab-guide").classList.add("active");

  reportStage.classList.remove("hidden");
  newScanNavBtn.classList.remove("hidden");
  requestAnimationFrame(() => moveTabIndicator(tabBtns[0], false));

  animateNum(document.getElementById("confidenceVal"), Number(pred.confidence_pct));
  animateNum(document.getElementById("unhealthyVal"), Number(pred.unhealthy_pct));

  const arc = document.getElementById("confidenceArc");
  const circumference = 351.86;
  const targetOffset = circumference * (1 - Number(pred.confidence_pct) / 100);
  arc.style.stroke = pred.is_healthy ? "#059669" : "#e11d48";

  const healthyBar = document.getElementById("healthyBar");
  const unhealthyBar = document.getElementById("unhealthyBar");

  if (hasAnime) {
    arc.style.strokeDashoffset = circumference;
    healthyBar.style.width = "0%";
    unhealthyBar.style.width = "0%";

    anime
      .timeline({ easing: "easeOutExpo" })
      .add({
        targets: [".specimen-tile", ".verdict-tile", ".ring-tile"],
        translateY: [20, 0],
        opacity: [0, 1],
        duration: 550,
        delay: anime.stagger(80),
      })
      .add(
        {
          targets: arc,
          strokeDashoffset: [circumference, targetOffset],
          duration: 950,
        },
        "-=420"
      )
      .add(
        {
          targets: healthyBar,
          width: `${pred.healthy_pct}%`,
          duration: 750,
        },
        "-=800"
      )
      .add(
        {
          targets: unhealthyBar,
          width: `${pred.unhealthy_pct}%`,
          duration: 750,
        },
        "-=750"
      )
      .add(
        {
          targets: ".tabs-shell",
          translateY: [18, 0],
          opacity: [0, 1],
          duration: 500,
        },
        "-=550"
      )
      .add(
        {
          targets: ".anim-read-item",
          translateY: [10, 0],
          opacity: [0, 1],
          duration: 380,
          delay: anime.stagger(45),
        },
        "-=350"
      );
  } else {
    arc.style.strokeDashoffset = targetOffset;
    healthyBar.style.width = `${pred.healthy_pct}%`;
    unhealthyBar.style.width = `${pred.unhealthy_pct}%`;
  }
}

uploadForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  if (!selectedFile) {
    showUploadError("Please select or drop a leaf photo first.");
    return;
  }

  const formData = new FormData();
  formData.append("image", selectedFile);

  setScanning(true);
  try {
    const res = await fetch("/api/predict", { method: "POST", body: formData });
    const data = await res.json();
    if (!res.ok) {
      showUploadError(data.error || "Failed to analyze leaf image.");
      return;
    }
    renderReport(data);
  } catch (err) {
    showUploadError(`Network error: ${err.message}`);
  }
});

window.addEventListener("resize", () => {
  const activeTab = document.querySelector(".tab-btn.active");
  if (activeTab && !reportStage.classList.contains("hidden")) {
    moveTabIndicator(activeTab, false);
  }
});

document.addEventListener("DOMContentLoaded", initPageAnimations);
