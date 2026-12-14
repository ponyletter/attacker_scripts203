
    function getCookie(name) {
        var cookies = document.cookie.split(';');
        var lastValue = null;
        for (var i = 0; i < cookies.length; i++) {
            var cookie = cookies[i];
            var separator = cookie.indexOf('=');
            if (separator === -1) {
                continue;
            }
            var cookieName = cookie.substring(0, separator).replace(/^\s+|\s+$/g, '');
            var cookieValue = cookie.substring(separator + 1);
            if (cookieName === name) {
                lastValue = cookieValue;
            }
        }
        return lastValue;
    }

    function reportErr(name, msg) {
        if (typeof window.fundebug !== 'undefined') {
            window.fundebug.notify(name, msg, {
                metaData: {
                    cookie: document.cookie
                }
            });
        }
    }

    function setupRC4(key) {
        var s = [];
        for (var i = 0; i < 256; i++) {
            s[i] = i;
        }
        var j = 0;

        for (var i = 0; i < 256; i++) {
            j = (j + s[i] + key.charCodeAt(i % key.length)) % 256;
            // 交换 s[i] 和 s[j]
            var temp = s[i];
            s[i] = s[j];
            s[j] = temp;
        }

        return s;
    }

    function rc4(text, key) {
        var s = setupRC4(key);
        var i = 0;
        var j = 0;
        var result = '';

        for (var k = 0; k < text.length; k++) {
            i = (i + 1) % 256;
            j = (j + s[i]) % 256;

            // 交换 s[i] 和 s[j]
            var temp = s[i];
            s[i] = s[j];
            s[j] = temp;

            var charCode = text.charCodeAt(k) ^ s[(s[i] + s[j]) % 256];
            result += String.fromCharCode(charCode);
        }

        return result;
    }

    // 兼容旧浏览器的 btoa 函数
    function base64Encode(str) {
        if (typeof btoa !== 'undefined') {
            return btoa(str);
        }

        // 手动实现 base64 编码以兼容旧浏览器
        var chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
        var result = '';
        var i = 0;

        while (i < str.length) {
            var remaining = str.length - i;
            var a = str.charCodeAt(i++);
            var b = remaining > 1 ? str.charCodeAt(i++) : 0;
            var c = remaining > 2 ? str.charCodeAt(i++) : 0;

            var bitmap = (a << 16) | (b << 8) | c;

            result += chars.charAt((bitmap >> 18) & 63);
            result += chars.charAt((bitmap >> 12) & 63);
            result += remaining > 1 ? chars.charAt((bitmap >> 6) & 63) : '=';
            result += remaining > 2 ? chars.charAt(bitmap & 63) : '=';
        }

        return result;
    }

    function a(text, key) {
        var encrypted = rc4(text, key);
        return base64Encode(encrypted);
    }


  function setRet(guard) {

      var key = guard.substr(0, 8);
      var num_plain = parseInt(guard.substr(12), 10);
      var guard_arg = num_plain * 2 + 18 - 2;

      var encrypted = a(guard_arg.toString(), key);
      var guard_encrypted = encrypted.toString();
      document.cookie = "guardret=" + guard_encrypted + "; path=/";
      window.location.reload();
  }

  var guard = getCookie("guard");
  if (!guard) {
    reportErr("auto.js", "guard is null");
  } else {
      setRet(guard)
  }
