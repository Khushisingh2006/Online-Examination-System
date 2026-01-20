let warning = 0;
document.addEventListener("visibilitychange", function(){
    if(document.hidden){
        warning++;
        alert("Tab switching detected! Warning: " + warning);
    }
});
