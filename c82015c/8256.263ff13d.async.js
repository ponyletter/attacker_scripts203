"use strict";(self.webpackChunkapifox_renderer=self.webpackChunkapifox_renderer||[]).push([["8256"],{892739:function(r,e,o){o.d(e,{sandboxContextMap:()=>t});let t={"en-US":{appScriptMainObjects:"$$",apiExtend:`apiExtend = (sandbox) => {
      return {
        dataSource: () => {
          const error = new Error(
            'WEB_NO_SUPPORT_ERROR: Web app does not support database operations yet. ',
          );
          sandbox.error(error);
          throw error;
        },
        execute: () => {
          const error = new Error(
            'WEB_NO_SUPPORT_ERROR: Web app does not support calls to external programs yet. ',
          );
          sandbox.error(error);
          throw error;
        },
        executeAsync: () => {
          const error = new Error(
            'WEB_NO_SUPPORT_ERROR: Web app does not support calls to external programs yet. ',
          );
          sandbox.error(error);
          throw error;
        },
        __json5Parse: () => {
          const error = new Error(
            'WEB_NO_SUPPORT_ERROR: Web app does not support calls to external programs yet. ',
          );
          sandbox.error(error);
          throw error;
        },
        liveRequire: {
          bind: true,
          fn: function tmp() {
            const error = new Error(
              'WEB_NO_SUPPORT_ERROR: Web app does not support dynamic import external libraries yet. ',
            );
            sandbox.error(error);
            throw error;
          },
        },
      };
    }`},"zh-CN":{appScriptMainObjects:"$$",apiExtend:`apiExtend = (sandbox) => {
      return {
        dataSource: () => {
          const error = new Error('WEB_NO_SUPPORT_ERROR: Web 版本暂不支持数据库操作');
          sandbox.error(error);
          throw error;
        },
        execute: () => {
          const error = new Error('WEB_NO_SUPPORT_ERROR: Web 版本暂不支持调用外部程序');
          sandbox.error(error);
          throw error;
        },
        executeAsync: () => {
          const error = new Error('WEB_NO_SUPPORT_ERROR: Web 版本暂不支持调用外部程序');
          sandbox.error(error);
          throw error;
        },
        __json5Parse: () => {
          const error = new Error('WEB_NO_SUPPORT_ERROR: Web 版本暂不支持调用外部程序');
          sandbox.error(error);
          throw error;
        },
        liveRequire: {
          bind: true,
          fn: function tmp() {
            const error = new Error('WEB_NO_SUPPORT_ERROR: Web 版本暂不支持动态引入外部库');
            sandbox.error(error);
            throw error;
          },
        },
      };
    }`}}}}]);