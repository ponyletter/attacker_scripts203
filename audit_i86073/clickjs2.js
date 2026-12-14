window.onload = function() {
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

    // 兼容IE8的事件监听器
    function addEvent(element, event, handler) {
        if (element.addEventListener) {
            element.addEventListener(event, handler, false);
        } else if (element.attachEvent) {
            element.attachEvent('on' + event, handler);
        }
    }

    // 兼容IE8的getBoundingClientRect
    function getElementPosition(element) {
        if (element.getBoundingClientRect) {
            return element.getBoundingClientRect();
        } else {
            // 降级处理
            var rect = {
                left: element.offsetLeft,
                top: element.offsetTop,
                width: element.offsetWidth,
                height: element.offsetHeight
            };
            return rect;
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

    function getByClassName(className, root) {
        root = root || document;
        if (root.getElementsByClassName) {
            return root.getElementsByClassName(className)[0] || null;
        }
        var elements = root.getElementsByTagName('*');
        for (var i = 0; i < elements.length; i++) {
            if ((' ' + elements[i].className + ' ').indexOf(' ' + className + ' ') !== -1) {
                return elements[i];
            }
        }
        return null;
    }

    function getText(element) {
        return typeof element.textContent !== 'undefined' ? element.textContent : element.innerText;
    }

    function setText(element, value) {
        if (typeof element.textContent !== 'undefined') {
            element.textContent = value;
        } else {
            element.innerText = value;
        }
    }

    var image = getByClassName('clickableImg');
    var word = getByClassName('word');
    if (!image || !word) {
        reportErr("click.js", "challenge element is null");
        return;
    }

    var url = '/_guard/click.jpg?t=' + new Date().getTime();
    image.style.backgroundImage = 'url("' + url + '")';
    word.style.backgroundImage = 'url("' + url + '")';

    var img = new Image();
    var clickPoints = [];

    // 显示错误代码
    var err = getCookie('_err');
    if (err) {
        var headerText = document.getElementById('headerText');
        if (headerText) {
            setText(headerText, getText(headerText) + ' (Error: ' + err + ')');
        }
    }

    // Wait for image to load before getting word cookie
    img.onload = function() {
        var imgHeight = img.height;
        image.style.height = (imgHeight - 50) + 'px';

        var guard = getCookie('guard');
        if (!guard) {
            reportErr("click.js", "guard is null");
            return;
        }
        var imgContainer = getByClassName('img-container');
        if (!imgContainer) {
            reportErr("click.js", "imgContainer is null");
            return;
        }

        addEvent(imgContainer, 'click', function(event) {
            event = event || window.event; // IE8兼容性
            var rect = getElementPosition(imgContainer);
            var x = Math.round(event.clientX - rect.left);
            var y = Math.round(event.clientY - rect.top);

            // Save clicked coordinates to array
            clickPoints.push({x: x, y: y});

            var marker = document.createElement('div');
            marker.className = 'marker';
            if (marker.textContent !== undefined) {
                marker.textContent = clickPoints.length;
            } else {
                marker.innerText = clickPoints.length; // IE8兼容性
            }
            marker.style.left = x + 'px';
            marker.style.top = y + 'px';
            imgContainer.appendChild(marker);

            // After 3 clicks, output coordinates
            if (clickPoints.length >= 3) {
                // Format coordinates as string
                var coordsString = '';
                for (var i = 0; i < clickPoints.length; i++) {
                    if (i > 0) coordsString += '|';
                    coordsString += clickPoints[i].x + ',' + clickPoints[i].y;
                }
                var key = guard.substr(0, 8);
                var encrypted = a(coordsString, key);

                document.cookie = "guardret=" + encrypted + "; path=/";
                window.location.reload();
            }
        });
    };
    img.src = url;
};
