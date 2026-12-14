"use strict";(self.webpackChunkapifox_renderer=self.webpackChunkapifox_renderer||[]).push([["96271"],{747392:function(e,a,r){r.d(a,{Cb:()=>i,RE:()=>u,_K:()=>l,jo:()=>c});var s,t,o,n,l=((s={}).MOCK="mock",s.NORMAL="normal",s.CLOUDMOCK="cloudMock",s.SYSTEM="system",s.SELF_HOSTED_MOCK="SELF_HOSTED_MOCK",s),i=((t={}).EXTERNAL_SCRIPT="___label_placeholder__external_script___",t.EXTERNAL_SCRIPT_IN="___label_placeholder__external_script__in___",t.EXTERNAL_SCRIPT_OUT="___label_placeholder__external_script__out___",t.EXTERNAL_SCRIPT_ERR="___label_placeholder__external_script__err___",t.PROCESSOR="___label_placeholder__processor___",t.PROCESSOR_IN="___label_placeholder__processor__in___",t.PROCESSOR_OUT="___label_placeholder__processor__out___",t),c=((o={}).Free="free",o.Token="token",o),u=((n={}).PASSWORD="password",n.PUBLIC_KEY="publicKey",n.PASSPHRASE="passphrase",n.PASSWORD_AND_PUBLIC_KEY="passwordAndPublicKey",n)},493337:function(e,a,r){r.d(a,{Ay:()=>p,fc:()=>i,pk:()=>c});var s=r(361926),t=r(108160),o=r(793536),n=r(957481),l=r(194609);function i(e){return e?`\`${e.replace(/`/g,"\\`")}\``:'""'}function c(){return`
  ____string2Array = function(value) {
    if(typeof value === 'object'){
      return value;
    }
    try {
      return JSON.parse(value);
    } catch (e) {
      return value;
    }
  }
  ____string2Number = function(value, errorMsg) {
   if(typeof value !== 'string'){
     return value;
   }
   if (/^\\-?\\d+$/.test(value)) {
       return parseInt(value);
   } else if (/^\\-?\\d+\\.\\d+$/.test(value)) {
       return parseFloat(value);
   } else {
       throw new Error(errorMsg || '${(0,n.a)({id:"assertion.datatypeMismatch"})}')
   }
 }

  ____formatValues = function(value, stringCompareValue, comparison) {
   try{
     const isNumberComparisons = ['isBelow', 'isAtMost', 'isAbove', 'isAtLeast'].includes(comparison);
     const isCollectionComparisons = ['isOneOf', 'notOneOf'].includes(comparison);
     let compareValue;
     switch (typeof value) {
         case 'string':
             if (isNumberComparisons) {
                value = ____string2Number(value);
                compareValue = ____string2Number(stringCompareValue);
             } else if (isCollectionComparisons) {
                compareValue = ____string2Array(stringCompareValue);
             } else if (comparison === 'exists' || comparison === 'notExist') {
                value = /^({%.*%})|({{.*}})$/.test(value) ? undefined : value;
             } else {
                compareValue = stringCompareValue;
             }
             break;
         case 'object':
             const isArray = value instanceof Array;
             if (isNumberComparisons) {
                 throw new Error('${(0,n.a)({id:"assertion.numberComparisons.object.part1"})} ' + comparison + ' ${(0,n.a)({id:"assertion.numberComparisons.object.part2"})}')
             } else if (isCollectionComparisons && isArray) {
              throw new Error('${(0,n.a)({id:"assertion.numberComparisons.array.part1"})} ' + comparison + ' ${(0,n.a)({id:"assertion.numberComparisons.array.part2"})}')
            } else if (
              isArray &&
              comparison === 'include' &&
              value.includes(stringCompareValue)
            ) {
              compareValue = stringCompareValue;
            } else {
              try {
                  compareValue = JSON.parse(stringCompareValue);
              } catch (e) {
                  compareValue = stringCompareValue;
              }
            }
             break;
         case 'boolean':
             if (isNumberComparisons || isCollectionComparisons) {
                 throw new Error('${(0,n.a)({id:"assertion.numberComparisons.boolean.part1"})} ' + comparison + ' ${(0,n.a)({id:"assertion.numberComparisons.boolean.part2"})}')
             }
             compareValue = stringCompareValue === 'true' ? true : (stringCompareValue === 'false' ? false : stringCompareValue);
             break;
           case 'bigint':
           case 'number':
             if (isNumberComparisons) {
               compareValue = ____string2Number(stringCompareValue);
             } else if (isCollectionComparisons) {
              compareValue = ____string2Array(stringCompareValue);
              value = '' + value;
            } else {
               compareValue = stringCompareValue;
               value = '' + value;
             }
             break;
         case 'null':
             if (isNumberComparisons) {
                 throw new Error('${(0,n.a)({id:"assertion.numberComparisons.null.part1"})} ' + comparison + ' ${(0,n.a)({id:"assertion.numberComparisons.null.part2"})}')
             }
             compareValue = stringCompareValue === 'null' ? null : stringCompareValue;
             break;
         default:
            if (isCollectionComparisons) {
              compareValue = ____string2Array(stringCompareValue);
            } else {
              compareValue = stringCompareValue;
            }
            break;
     }
     return { compareValue, value };
   } catch(e) {
     console.log(e);
     throw e;
   }
 }
 `}let u=(0,o.Jo)([s.sz,t.Zf]);function p(e){var a,r,s,t;let o="",n="",c="",p=!1,{extractSettings:m}=e,_=i((null==m?void 0:m.expression)||(null==e?void 0:e.path)||""),f=(null==(t=(null==m?void 0:m.expression)||(null==e?void 0:e.path)||"")?void 0:t.trim())||void 0,d=(null==m||null==(a=m.continueExtractorSettings)?void 0:a.JsonArrayValueIndexValue)||"",g=(null==m||null==(r=m.continueExtractorSettings)?void 0:r.isContinueExtractValue)||!1,b=0===d.length?void 0:d;switch(e.subject){case"responseText":o="const value = pm.response.text();";break;case"responseJson":o=`
          const expression = await ____replaceIn(${_});
          const JSONPath = require('jsonpath-plus').JSONPath;
          let jsonData;
          try {
            jsonData = pm.response.json();
          } catch(e) {
            let text = pm.response.text();
            const xml2js = require('xml2js');
            function removeXmlUselessPrefixAndSuffix(text) {
              const start = text.indexOf('<');
              const end = text.lastIndexOf('>');
              if (start === -1 || end === -1) {
                return text;
              }
              return text.substring(start, end + 1);
            }
            text = removeXmlUselessPrefixAndSuffix(text);
            let json;
            let xmlParseOptions = {
                explicitArray: false,
                trim: true,
                ignoreAttrs: true,
            };
            xml2js.parseString(text, xmlParseOptions, function (_, result) {
                jsonData = result;
            });
          }
          let value = JSONPath({
            json: jsonData,
            path: expression,
            wrap: false
          });

          if (${g} && ${b} !== undefined) {
            if (Array.isArray(value)) {
              value = Number(${b}) >= 0 ? value[${b}] : value[value.length + Number(${b})];
            } else {
              value = undefined;
            }
          }

          `;break;case"responseXml":o=`
          const xpath = require('xpath');
          const dom = require('xmldom').DOMParser;
          const xmlData = pm.response.text().replace(/^[^<]+/,'').replace(/^[^>]+$/,'');
          const doc = new dom().parseFromString(xmlData);
          const expression = await ____replaceIn(${_});
          const targetNodes = xpath.select(expression, doc);
          let value = undefined;
          if (targetNodes && targetNodes.length) {
            value = xpath.select("string(" + expression + ")", doc);
          }
          `;break;case"responseHeader":o=`
          const expression = await ____replaceIn(${_});
          const value = pm.response.headers.get(expression)
      `;break;case"responseCookie":o=`
          const expression = await ____replaceIn(${_});
          const value = pm.cookies.get(expression)
      `;break;case"httpCode":o=`
          const expression = await ____replaceIn(${_});
          const value = pm.response.code
      `;break;case"environment":o=`
          const expression = await ____replaceIn(${_});
          const value = pm.environment.get(expression)
      `;break;case"globals":o=`
          const expression = await ____replaceIn(${_});
          const value = pm.globals.get(expression)
      `;break;case"teamGlobals":o=`
      const expression = await ____replaceIn(${_});
      const value = pm.globals.get(expression, "TEAM")
  `;break;case"moduleVariables":o=`
      const expression = await ____replaceIn(${_});
      const value = pm.moduleVariables.get(expression)
  `;break;case"local":o=`
          const expression = await ____replaceIn(${_});
          const value = pm.variables.get(expression)
      `;break;case"duration":o="const value = pm.response.responseTime;";break;case"variable":o=`const value = await ____replaceIn(${_});`}let v=(null==(s=u[e.comparison])?void 0:s.hasMultipleValue)?JSON.stringify(e.multipleValue):i(e.value||"");switch(n=`
    const compareValue = await ____replaceIn(${v});
    const formattedValues = ____formatValues(value, compareValue, '${e.comparison}');
  `,e.comparison){case"equal":c="pm.expect(formattedValues.value).to.eql(formattedValues.compareValue);",p=!0;break;case"notEqual":c="pm.expect(formattedValues.value).to.not.eql(formattedValues.compareValue);",p=!0;break;case"isBelow":c="pm.expect(formattedValues.value).to.be.below(formattedValues.compareValue);",p=!0;break;case"isAtMost":c="pm.expect(formattedValues.value).to.be.at.most(formattedValues.compareValue);",p=!0;break;case"isAbove":c="pm.expect(formattedValues.value).to.be.above(formattedValues.compareValue);",p=!0;break;case"isAtLeast":c="pm.expect(formattedValues.value).to.be.at.least(formattedValues.compareValue);",p=!0;break;case"match":c=`pm.expect(formattedValues.value).to.match(${e.value});`,p=!0;break;case"include":c="pm.expect(formattedValues.value).to.include(formattedValues.compareValue);",p=!0;break;case"notInclude":c="pm.expect(formattedValues.value).to.not.include(formattedValues.compareValue);",p=!0;break;case"exists":c=`pm.expectWithKey({key:${i(f||"")},value: value === null ? '' : formattedValues.value }).to.exist`,p=!0;break;case"notExist":c=`pm.expectWithKey({key:${i(f||"")},value: value === null ? '' : formattedValues.value }).to.not.exist`,p=!0;break;case"isEmpty":c=`
        if(value === null) {
          pm.expect(value).to.be.null
        } else {
          pm.expect(value).to.be.empty
        }
      `,n="";break;case"isNotEmpty":c=`
        if(value === null){
          pm.expect(value).to.not.be.null
        } else if(value === undefined) {
          pm.expect(value).to.not.be.undefined
        } else {
          pm.expect(String(value)).to.not.be.empty
        }
      `,n="";break;case"isOneOf":c="pm.expect(formattedValues.value).to.oneOf(formattedValues.compareValue);",p=!0;break;case"notOneOf":c="pm.expect(formattedValues.value).to.not.oneOf(formattedValues.compareValue);",p=!0}return{script:`
  async function ____replaceIn(value) {
    if (typeof pm.variables.replaceInAsync === 'function') {
      return await pm.variables.replaceInAsync(value);
    }
    return pm.variables.replaceIn(value);
  };

  ;(async () => {
    try {
      const formattedName = await ____replaceIn(${i((0,l.getAssertionName)(e))});
      pm.test(formattedName, async function(done) {
        try {
          ${o}
          ${n}
          ${c}
          done();
        } catch (err) {
          done(err);
        }
      });
    } catch(e) {
      setImmediate(() => { throw e });
    }
  })();`,needCommonAssertionScript:p}}},617138:function(e,a,r){r.r(a),r.d(a,{default:()=>c,transformSshConfig:()=>i});var s=r(664283),t=r(957481),o=r(747392),n=r(493337);function l(e){if(!e)return"''";let a=(0,n.fc)(e);return`pm.variables.replaceIn(${a})`}function i(e){var a,r,s,t;let{host:o,port:n,username:l,authMethod:i,useTunnel:c}=e,u="",p="",m="";return"passwordAndPublicKey"===i&&(u=null!=(a=e.privateKeyDir)?a:"",p=null!=(r=e.password)?r:"",e.passphrase&&(m=e.passphrase)),"publicKey"===i&&(u=null!=(s=e.privateKeyDir)?s:"",e.passphrase&&(m=e.passphrase)),"password"===i&&(p=null!=(t=e.password)?t:""),{host:o,port:n,username:l,password:p,privateKeyDir:u,passphrase:m,useTunnel:c}}function c(e,a,r){var i,c;let u,p=e.connectionId?a[e.connectionId]:void 0,m=e.expression;if((null==p?void 0:p.type)==="redis"&&"command"!==e.redisMode){m=null!=(i=e.redisBaseExpression)?i:""}if(!e.connectionId||!m&&(null==p?void 0:p.type)!=="mongodb"||!e.name)return null;let{name:_,extractors:f,printResults:d,operationType:g="findOne",collectionName:b,queryWhere:v,document:y,updateContent:x,command:h}=e;if(p){let e=r?p.configs[r]:void 0;(!e||e.useDefault)&&(e=p.configs.default);let{host:a,port:i,username:$,password:C,database:w,authSource:V,connectionUri:O,redisType:S}=e||{},I=(O||"").replace(/%7B%7B([^%]+?)%7D%7D/gi,(e,a)=>`{{${a}}}`),{type:D}=p;if(a){let r,O,E;if("mongodb"===D)if("command"===g){if(!h)return null}else{if(!b)return null;if("insertOne"===g||"insertMany"===g){if(!y)return null}else if(("updateOne"===g||"updateMany"===g)&&!x||!v)return null}let N=(r=(0,s.hh)(),O=(0,s.Iu)(),E={GLOBAL:{oracle:`${r}/api-manage/processor/database/oracle`,mysql:`${r}/api-manage/processor/database/mysql`},CN:{oracle:`${r}/app/processor/database/oracle/`,mysql:`${r}/app/processor/database/mysql/`}},null!=(c=E[O])?c:E.CN),A=`
        let newVariableName, newJsonPath;
      `;null==f||f.forEach(e=>{let{variableName:a,variableType:r,jsonPath:s}=e;a&&(A+=`
          if (typeof pm.variables.replaceInAsync === 'function') {
            newVariableName = await pm.variables.replaceInAsync(${(0,n.fc)(a)});
            newJsonPath = await pm.variables.replaceInAsync(${(0,n.fc)(s||"$")});
          } else {
            newVariableName = ${l(a)};
            newJsonPath = ${l(s||"$")};
          }
          pm.${"local"===r?"variables":r}.set(newVariableName, require('jsonpath-plus').JSONPath({
            json: results,
            path: newJsonPath,
            wrap: false
          }));`)});let k=JSON.stringify((0,t.a)({id:`database.operationType.${g}`}));u=`
      ;(async () => {
        try{
          async function ____replaceIn(value) {
            if (typeof pm.variables.replaceInAsync === 'function') {
              return await pm.variables.replaceInAsync(value);
            }

            if (typeof value === 'string') {
              return pm.variables.replaceIn(value);
            }

            let result = value;
            if (value && typeof value === 'object') {
              if (Array.isArray(value)) {
                result = [];

                for (const item of result) {
                  const newItem = await ____replaceIn(item);
                  result.push(newItem);
                }
              } else {
                result = {};
                for (const key in value) {
                  const item = value[key];
                  const newItem = await ____replaceIn(item);

                  result[key] = newItem;
                }
              }
            }

            return result;
          }

          const processorIn = "${o.Cb.PROCESSOR_IN}";
          const mongoDBOperationType = '${g}';
          const expression = await ____replaceIn(${(0,n.fc)(null!=m?m:"")});
          const type = await ____replaceIn(${(0,n.fc)(p.type)});
          const mongoDBCollectionName = await ____replaceIn(${(0,n.fc)(null!=b?b:"")});
          const mongoDBQueryWhere = await ____replaceIn(${(0,n.fc)(null!=v?v:"")});
          const mongoDBDocument = await ____replaceIn(${(0,n.fc)(null!=y?y:"")});
          const mongoDBUpdateContent = await ____replaceIn(${(0,n.fc)(null!=x?x:"")});
          const mongoDBCommand = await ____replaceIn(${(0,n.fc)(null!=h?h:"")});

          const isMongoDB = type === 'mongodb';
          const mongoDBOperationMessage = ${k};

          async function ____getDataSourceMethod() {
            if (isMongoDB) {
              return mongoDBOperationType;
            }

            return 'query';
          }

          async function ____getMethodArgs() {
            if (isMongoDB) {
              const result = [];
              if (mongoDBOperationType === 'command') {
                result.push({ script: mongoDBCommand });
              } else {
                result.push({ script: mongoDBCollectionName, noJson5Parse: true });

                if (['insertOne', 'insertMany'].includes(mongoDBOperationType)) {
                  result.push({ script: mongoDBDocument });
                } else {
                  result.push({ script: mongoDBQueryWhere });

                  if (['updateOne', 'updateMany'].includes(mongoDBOperationType)) {
                    result.push({ script: mongoDBUpdateContent });
                  }
                }
              }

              return result.map(({ script, noJson5Parse }) => {
                if (noJson5Parse) {
                  return script;
                }

                return pm.__json5Parse(script, {
                  isUseMongodbQueryParser: true,
                });
              });
            }

            return [expression];
          }

          async function ____mongoDBConsole() {
            if (mongoDBOperationType === 'command') {
              console.log(processorIn, mongoDBOperationMessage);
            } else {
              console.log(processorIn, mongoDBOperationMessage, mongoDBCollectionName);
            }
          }

          async function ____generateDataSourceConfig() {
            const config = await ____replaceIn({
              type: ${(0,n.fc)(p.type)},
              host: ${(0,n.fc)(a)},
              port: ${(0,n.fc)(i)},
              username: ${(0,n.fc)($)},
              password: ${(0,n.fc)(null!=C?C:"")},
              database: ${(0,n.fc)(null!=w?w:"")},
              authSource: ${(0,n.fc)(null!=V?V:"")},
              connectionUri: ${(0,n.fc)(I)},
              redisType: ${(0,n.fc)(null!=S?S:"")},
              sshConfig: ${!(null==e?void 0:e.sshConfig)?"{}":function(e){var a,r,s,t;if(!e)return"{}";let{host:o,port:l,username:i,authMethod:c,useTunnel:u}=e,p="",m="",_="";return"passwordAndPublicKey"===c&&(p=null!=(a=e.privateKeyDir)?a:"",m=null!=(r=e.password)?r:"",e.passphrase&&(_=e.passphrase)),"publicKey"===c&&(p=null!=(s=e.privateKeyDir)?s:"",e.passphrase&&(_=e.passphrase)),"password"===c&&(m=null!=(t=e.password)?t:""),`{
    host: ${(0,n.fc)(o)},
    port: ${(0,n.fc)(null!=l?l:"")},
    username: ${(0,n.fc)(i)},
    password: ${(0,n.fc)(m)},
    privateKeyDir: ${(0,n.fc)(p)},
    passphrase: ${(0,n.fc)(_)},
    useTunnel: ${u},
  }`}(e.sshConfig)},
            });
            config.connectionUri = config.connectionUri
              .replaceAll('%7B%7B', '{{')
              .replaceAll('%7D%7D', '}}');
            config.port = parseInt(config.port) || undefined;
            return config;
          }

          const config = await ____generateDataSourceConfig();
          const method = await ____getDataSourceMethod();
          const args = await ____getMethodArgs();

          pm.dataSource(config)[method](...args, async (error, results) => {
            if (!isMongoDB) {
              console.log('${o.Cb.PROCESSOR_IN}', expression);
            } else {
              await ____mongoDBConsole();
            }

              if (error) {
                const errorMessage = typeof error === 'string' ? error : error.message;
                let nextErrorMessage;

                if (errorMessage.indexOf('DPI-1047') !== -1) {
                  nextErrorMessage = ${JSON.stringify((0,t.a)({id:"databaseScript.connect.error"},{name:_})+(0,t.a)({id:"databaseScript.oracle.tips"},{link:N.oracle}))};
                } else if (errorMessage.indexOf('OB_JAVA_NOT_FOUND') !== -1) {
                  nextErrorMessage = ${JSON.stringify((0,t.a)({id:"databaseScript.connect.error"},{name:_})+(0,t.a)({id:"databaseScript.oceanbaseOracle.javaTips"}))};
                } else if (errorMessage.indexOf('ER_NOT_SUPPORTED_AUTH_MODE') !== -1) {
                  nextErrorMessage = ${JSON.stringify((0,t.a)({id:"databaseScript.connect.error"},{name:_})+(0,t.a)({id:"databaseScript.mysql.tips"},{link:N.mysql}))};
                } else {
                  nextErrorMessage = ${JSON.stringify((0,t.a)({id:"databaseScript.connect.error"},{name:_}))} + errorMessage;
                }

                if (typeof error === 'string') {
                  error = new Error(nextErrorMessage);
                } else {
                  error.message = nextErrorMessage;
                }

                console.error('${o.Cb.PROCESSOR_OUT}', nextErrorMessage);
              } else {
                ${d?`console.log('${o.Cb.PROCESSOR_OUT}', results);`:""}
                ${A}
              }
          });
        } catch(error) {
          error.message = ${JSON.stringify((0,t.a)({id:"databaseScript.connect.error"},{name:_}))} + error.message;
          setImmediate(() => { throw new Error(error.message) });
        }
      })();
    `}else{let e=[];a||e.push(`${(0,t.a)({id:"databaseScript.host"})}`),u=`throw new Error(${JSON.stringify((0,t.a)({id:"databaseScript.config.error"},{name:_,config:e.join(", ")}))})`}}else u=`throw new Error(${JSON.stringify((0,t.a)({id:"databaseScript.connect.error.noExisted"},{name:_}))})`;return{script:u}}},194609:function(e,a,r){r.r(a),r.d(a,{getAssertionName:()=>n});var s=r(361926),t=r(108160),o=r(793536);function n(e){var a,r,n,l;if(e.name)return e.name;let i=(0,o.Jo)([s.bp,t.CT,t.R5]),c=(0,o.Jo)([s.sz,t.Zf,t.u7]),u="";u=(null==(a=i[e.subject])?void 0:a.hasPath)?(null==e||null==(n=e.extractSettings)?void 0:n.expression)||(null==e?void 0:e.path)||(null==(l=i[e.subject])?void 0:l.label):null==(r=i[e.subject])?void 0:r.label;let p=c[e.comparison],m=(null==p?void 0:p.label)||"",_=(null==p?void 0:p.hasValue)?e.value:"";return`${u} ${m} ${_}`}}}]);