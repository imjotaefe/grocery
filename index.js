const { exec } = require('child_process');

const url = "http://www.fazenda.pr.gov.br/nfce/qrcode?p=41240803644587000674651020001444001846396789|2|1|1|357C476EE1E6219B1C1AAE91CF93AFBADCBBA6B3"
exec(`python mercado.py "${url}"`, (error, stdout, stderr) => {
    if (error) {
        console.error(`Erro: ${error.message}`);
        return;
    }
    if (stderr) {
        console.error(`stderr: ${stderr}`);
        return;
    }
    console.log(`stdout: ${stdout}`);
});