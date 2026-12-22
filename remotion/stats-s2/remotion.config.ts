import {Config} from '@remotion/cli/config';
import fs from 'fs';
Config.setChromiumOpenGlRenderer('swangle');
// here: a packed Chromium (remotion.media is blocked); on GitHub runners Remotion fetches its own browser
if (fs.existsSync('/tmp/chromium')) { Config.setBrowserExecutable('/tmp/chromium'); Config.setChromeMode('chrome-for-testing'); }
Config.setConcurrency(4);
