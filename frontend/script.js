document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('transcribe-form');
    const urlInput = document.getElementById('url-input');
    const submitBtn = document.getElementById('submit-btn');
    const btnText = submitBtn.querySelector('.btn-text');
    const spinner = document.getElementById('loading-spinner');
    const outputText = document.getElementById('output-text');
    const copyBtn = document.getElementById('copy-btn');
    const copyText = document.getElementById('copy-text');

    // Jelenleg ide lehet majd beírni az igazi Backend API URL-t
    // pl. const API_URL = "https://a-te-backend-url-ed.onrender.com/transcribe";
    const API_URL = null; 

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const url = urlInput.value.trim();
        const platform = document.querySelector('input[name="platform"]:checked').value;
        
        if (!url) return;

        // UI Frissítése töltés közben
        setLoadingState(true);
        outputText.value = "";
        
        try {
            if (API_URL) {
                // Igazi Backend hívás
                const response = await fetch(API_URL, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ url, platform })
                });
                
                if (!response.ok) throw new Error('Hiba történt a feldolgozás során');
                
                const data = await response.json();
                outputText.value = data.text;
            } else {
                // DEMÓ MÓD: Szimulált várakozás és válasz
                await simulateDelay(2500); // 2.5mp várakozás
                
                let simulatedResult = "";
                if (platform === 'instagram') {
                    simulatedResult = "Ez egy demó leirat egy Instagram Reel videóhoz. A valós backend csatlakoztatása után az AI itt jeleníti meg az igazi szöveget. \n\nA videóban elhangzó tartalom pontosan így fog megjelenni bekezdésekkel tagolva.";
                } else if (platform === 'tiktok') {
                    simulatedResult = "TikTok videó leirata (Demó). Itt fog megjelenni a szöveg, amelyet a Python script generál a Whisper AI segítségével. \n\nNagyon gyors és pontos lesz!";
                } else {
                    simulatedResult = "YouTube videó transzkripció demó. A YouTube videók általában hosszabbak, így a Whisper AI-nak több időre van szüksége a feldolgozáshoz.";
                }
                
                outputText.value = simulatedResult;
            }
        } catch (error) {
            console.error("Hiba:", error);
            outputText.value = "❌ Hiba történt a feldolgozás során. Kérjük, ellenőrizd a linket, vagy próbáld újra később.";
        } finally {
            setLoadingState(false);
        }
    });

    copyBtn.addEventListener('click', async () => {
        const textToCopy = outputText.value;
        if (!textToCopy) return;

        try {
            await navigator.clipboard.writeText(textToCopy);
            
            // Sikeres másolás UI visszajelzés
            const originalHTML = copyBtn.innerHTML;
            copyBtn.classList.add('copied');
            copyBtn.innerHTML = `
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>
                <span>Másolva!</span>
            `;
            
            setTimeout(() => {
                copyBtn.classList.remove('copied');
                copyBtn.innerHTML = originalHTML;
            }, 2000);
        } catch (err) {
            console.error('Sikertelen másolás:', err);
        }
    });

    function setLoadingState(isLoading) {
        if (isLoading) {
            submitBtn.disabled = true;
            submitBtn.style.opacity = "0.7";
            btnText.classList.add('hidden');
            spinner.classList.remove('hidden');
        } else {
            submitBtn.disabled = false;
            submitBtn.style.opacity = "1";
            btnText.classList.remove('hidden');
            spinner.classList.add('hidden');
        }
    }

    function simulateDelay(ms) {
        return new Promise(resolve => setTimeout(resolve, ms));
    }
});
