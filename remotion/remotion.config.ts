import {Config} from '@remotion/cli/config';
// GitHub runners: Remotion downloads its own headless Chrome; software WebGL for three.js.
Config.setChromiumOpenGlRenderer('swangle');
Config.setConcurrency(4);
