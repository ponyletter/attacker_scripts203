"use strict";(self.webpackChunkapifox_renderer=self.webpackChunkapifox_renderer||[]).push([["67930"],{82433:function(e,t,a){a.r(t),a.d(t,{EventBuilder:()=>p});var r=a(526838),s=a(493337),o=a(617138),n=a(957481),i=a(747392);(0,n.a)({id:"extractor.regNotMatch"});var l=a(398380);class p{buildEvent(e,t){var a,r,p,c,u,m,h;let d,{type:v,data:x,enable:f}=e;if(!f||void 0===x)return null;let b=null;switch(v){case"assertion":b=(0,s.Ay)(x);break;case"extractor":b=function(e){var t,a;if(!e.variableName)return null;let r=!1,o="",{extractSettings:l}=e,p="all"===e.extractRange,c=(null==l?void 0:l.expression)||(null==e?void 0:e.expression)||"",u=(0,s.fc)(c),m=(null==l||null==(t=l.continueExtractorSettings)?void 0:t.JsonArrayValueIndexValue)||"",h=(null==l||null==(a=l.continueExtractorSettings)?void 0:a.isContinueExtractValue)||!1,d=0===m.length?void 0:m;switch(e.subject){case"responseText":if(o="let value = pm.response.text();",r=!0,!p&&void 0!==e.extractRange){let t=(0,s.fc)(e.template);o+=`
            const expression = ${(null==l?void 0:l.expression)||(null==e?void 0:e.expression)||""};
            value = ____regExtract(value, expression, ${t})
            `}break;case"responseJson":o=p?`
      const jsonData = pm.response.json();
      let value = jsonData;`:`
          const expression = await ____replaceIn(${u});
          const JSONPath = require('jsonpath-plus').JSONPath;
          const jsonData = pm.response.json();
          let value = JSONPath({
            json: jsonData,
            path: expression,
            wrap: false
          });


          if (${h} && ${d} !== undefined) {
            if (Array.isArray(value)) {
              value = Number(${d}) >= 0 ? value[${d}] : value[value.length + Number(${d})];
            } else {
              value = undefined;
            }
          }
          `;break;case"responseXml":o=p?`
      const xmlData = pm.response.text().replace(/^[^<]+/,'').replace(/^[^>]+$/,'');
      let value = xmlData;`:`
          const xpath = require('xpath');
          const dom = require('xmldom').DOMParser;
          const xmlData = pm.response.text().replace(/^[^<]+/,'').replace(/^[^>]+$/,'');
          const doc = new dom().parseFromString(xmlData);
          const expression = await ____replaceIn(${u});
          let value = xpath.select("string(" + expression + ")", doc);
          `;break;case"responseHeader":o=`
        const expression = await ____replaceIn(${u});
        let value = pm.response.headers.get(expression);
        `;break;case"responseCookie":o=`
        const expression = await ____replaceIn(${u});
        let value = pm.cookies.get(expression);
      `;break;case"duration":o="let value = pm.response.responseTime;"}let v=`
        switch (typeof value) {
          case 'object':
            value = JSON.stringify(value);
            break;
          default:
            value = String(value);
            break;
        }
      `,x=`const formattedName = await ____replaceIn(${(0,s.fc)(e.variableName.trim())});`,f="";switch(e.variableType){case"environment":x+="pm.environment.set(formattedName, value);",f=(0,n.a)({id:"extractor.variable.environment"});break;case"globals":e.shareScope&&"TEAM"===e.shareScope?(x+='pm.globals.set(formattedName, value, "TEAM");',f=(0,n.a)({id:"extractor.variable.teamGlobals"})):(x+="pm.globals.set(formattedName, value);",f=(0,n.a)({id:"extractor.variable.globals"}));break;case"moduleVariables":x+="pm.moduleVariables.set(formattedName, value);",f=(0,n.a)({id:"extractor.variable.moduleVariables"});break;case"local":x+="pm.variables.set(formattedName, value);",f=(0,n.a)({id:"extractor.variable.local"})}let b=(e,t,a)=>`'${e}' + ${t} + '${a}'`;return x+=`console.log('${i.Cb.PROCESSOR}', ${b((0,n.a)({id:"extractor.variable.hadBeenSet1"},{variableTypeName:f}),"formattedName",(0,n.a)({id:"extractor.variable.hadBeenSet2"}))} + ' ' + ${b((0,n.a)({id:"openBracket"}),"value",(0,n.a)({id:"closeBracket"}))})`,{script:`
      async function ____replaceIn(value) {
        if (typeof pm.variables.replaceInAsync === 'function') {
          return await pm.variables.replaceInAsync(value);
        }
        return pm.variables.replaceIn(value);
      };
      ;(async () => {
        try{
          ${o}
          ${v}
          ${x}
        } catch(e) {
          e.message = ${(0,s.fc)((0,n.a)({id:"extractor.error"},{name:e.variableName}))} + e.message;
          setImmediate(() => { throw e });
        }
      })();`,needCommonExtractorScript:r}}(x);break;case"httpApiExtractor":b=function(e){let{extracts:t}=e;if((0,l.isEmpty)(t))return null;let a="[]",r=t.some(e=>{let{paths:t}=e;return t[2].includes("XML")});try{a=JSON.stringify(t)}catch{}return{script:`let requestJSON, responseJSON;
      const extracts = ${a};
      function getJSONPath(paths, index) {
        const path = paths.slice(index).join('.');
        const root = path[0] === '[' ? '$' : '$.';
        return root + path;
      }
      function extractJSON(json, path) {
        const JSONPath = require('jsonpath-plus').JSONPath;
        return JSONPath({ json, path, wrap: false });
      }
      function getValue(propertyList, targetKey, keyName) {
        keyName = keyName || 'key';
        if (propertyList.filter) {
          const values = propertyList.filter(item => item[keyName] === targetKey);
          if (values.length === 1) {
            return values[0].value;
          } else if (values.length > 1) {
            return values.map(item => item.value);
          }
        } else if (propertyList.get) {
          return propertyList.get(targetKey);
        }
        return undefined;
      }
      ${r?`function getXPath(paths, index) {
        return "root/" + paths.slice(index).join("/")
      }
      function extractXml(text, path) {
        const xpath = require('xpath');
        const dom = require('xmldom').DOMParser;
        const xmlData = text.replace(/^[^<]+/,'').replace(/^[^>]+$/,'');
        const doc = new dom().parseFromString(xmlData);
        return xpath.select("string(" + path + ")", doc);
      }`:""}
      for (const { expression, paths } of extracts) {
        let value;
        try {
          if (paths[2] === 'request') {
            if (paths[3] === 'url') {
              value = pm.request.url.toString();
            } else if (paths[3] === 'headers' || paths[3] === 'header') {
              value = getValue(pm.request.headers, paths[4]);
            } else if (paths[3] === 'pathParams' || paths[3] === 'pathParam') {
              value = getValue(pm.request.url.variables, paths[4]);
            } else if (paths[3] === 'query' || paths[3] === 'params' || paths[3] === 'param') {
              value = getValue(pm.request.url.query, paths[4]);
            } else if (paths[3] === 'body') {
              const body = pm.request.body;
              const bodyData = body[body.mode];
              if (typeof bodyData === "string") {
                if (!requestJSON) {
                  requestJSON = JSON.parse(bodyData);
                }
                value = extractJSON(requestJSON, getJSONPath(paths, 4));
              } else {
                value = getValue(bodyData, paths[4]);
                if (value === undefined) {
                  value = extractJSON(body, getJSONPath(paths, 4));
                }
              }
            } else if (paths[3] === 'cookies' || paths[3] === 'cookie') {
              const cookies = pm.request.headers.get('Cookie') || '';
              if (paths[4]) {
                cookies.split(';').find(cookie => {
                  const splitIndex = cookie.indexOf('=');
                  const cookieKey = cookie.slice(0, splitIndex);
                  const cookieValue = cookie.slice(splitIndex + 1);
                  if (cookieKey === paths[4]) {
                    value = cookieValue;
                    return true;
                  }
                })
              } else {
                value = cookies;
              }
            } else {
              value = extractJSON(pm.request, getJSONPath(paths, 3));
            }
          } else if (paths[2] === 'response') {
            if (paths[3] === 'headers' || paths[3] === 'header') {
              value = getValue(pm.response.headers, paths[4]);
            } else if (paths[3] === 'cookies' || paths[3] === 'cookie') {
              value = getValue(pm.response.cookies, paths[4], 'name');
            } else if (paths[3] === 'body') {
              try {
                if (!responseJSON) {
                  responseJSON = pm.response.json();
                }
                value = extractJSON(responseJSON, getJSONPath(paths, 4));
              } catch (e) {
                value = pm.response.text();
              }

            } else {
              value = extractJSON(pm.response, getJSONPath(paths, 3));
            }
          } ${r?`else if (paths[2] === 'requestXML') {
            value = extractXml(pm.request.body.raw, getXPath(paths, 3));
          } else if (paths[2] === 'responseXML') {
            value = extractXml(pm.response.text(), getXPath(paths, 3));
          }`:""}

          if (value === null) {
            value = 'null'
          }

          pm.variables.set(expression, value);
        } catch (e) {
          console.log('httpApiExtractorScriptError', e)
        }
      }`}}(x);break;case"database":if(this.isServerBuild){b={isServerBuild:!0,data:x,environmentId:null==(r=this.environment)?void 0:r.id};break}if(!this.databaseConnectionMap)return null;b=(0,o.default)(x,this.databaseConnectionMap,null==(a=this.environment)?void 0:a.id);break;case"commonScript":b=(d=null!=(m=null==(u=this.commonScriptMap)||null==(c=u[null==x?void 0:x[0]])||null==(p=c.content)?void 0:p.trim())?m:"")?{script:d}:null;break;case"customScript":d=x.trim(),this.enableYAPICompatScript&&d&&1===t&&(h=x,d=`const assert = require('assert');
const status = pm.response.code;
const params = {};
let body = '';
try {
    body = pm.response.json();
} catch {
    body = pm.response.text();
}
const header = {};
const records = {};
const log = (...args) => console.log('log: ', ...args);
pm.request.url.query.toJSON().forEach(({ key, value }) => params[key] = value);
let requestBody = {};
try { requestBody = JSON.parse(pm.request.body.raw) } catch {};
Object.assign(params, requestBody)
pm.response.headers.toJSON().forEach(({ key, value }) => header[key] = value);
${h}`),b=d?{script:d}:null;break;case"delay":"number"==typeof x&&x>=0&&(b=(d=`setTimeout(()=>{}, ${x});`)?{script:d}:null);break;default:return null}return(null==b?void 0:b.script)&&(b.script=`
        if (JSON.setEnableBigInt) {
          JSON.setEnableBigInt(${this.enableBigInt});
        }
        ${b.script}
      `),b}build(e){let{preProcessors:t=[],postProcessors:a=[]}=e,r=[],o=!1,i=!1;return t.forEach((e,t)=>{var a;if("placeholder"===e.type)return;let s=this.buildEvent(e,0);if(!s)return;let{script:n,needCommonAssertionScript:l,needCommonExtractorScript:p,isServerBuild:c,...u}=s;l&&(o=!0),p&&(i=!0),r.push({listen:null!=(a=e.executionTiming)?a:"prerequest",script:{id:`preProcessors.${t}.${e.type}`,exec:n,type:"text/javascript"},extraData:c?{...u,isServerBuild:c}:void 0})}),a.forEach((e,t)=>{let a=this.buildEvent(e,1);if(!a)return;let{script:s,needCommonAssertionScript:n,needCommonExtractorScript:l,isServerBuild:p=!1,...c}=a;n&&(o=!0),l&&(i=!0),r.push({listen:"test",script:{id:`postProcessors.${t}.${e.type}`,exec:s,type:"text/javascript"},extraData:p?{...c,isServerBuild:p}:void 0})}),o&&r.unshift({listen:"prerequest",script:{id:"commonScript.assertion",exec:(0,s.pk)(),type:"text/javascript"}}),i&&r.unshift({listen:"prerequest",script:{id:"commonScript.extractor",exec:`
  ____regExtract = function(text, reg, template) {
   let matchContent;
   text.replace(reg, function (match) {
       matchContent = match;
       return '';
   });
   if (matchContent === undefined) {
     throw new Error('${(0,n.a)({id:"extractor.regNotMatch"})}');
   } else {
     return matchContent.replace(reg,template)
   }
 }
 `,type:"text/javascript"}}),r}constructor(e={}){var t;(0,r._)(this,"commonScriptMap",void 0),(0,r._)(this,"databaseConnectionMap",void 0),(0,r._)(this,"environment",void 0),(0,r._)(this,"isServerBuild",!1),(0,r._)(this,"enableBigInt",void 0),(0,r._)(this,"enableYAPICompatScript",void 0),this.isServerBuild=null!=(t=e.isServerBuild)&&t,this.environment=e.environment,this.commonScriptMap=e.commonScriptMap,this.databaseConnectionMap=e.databaseConnectionMap,this.enableBigInt=e.enableBigInt,this.enableYAPICompatScript=e.enableYAPICompatScript}}}}]);