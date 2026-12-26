# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-util-crypto
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Zero-dependency browser-safe UUID and byte-encoding helpers
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:8c0a067b179bb11714e3fc6bd9ef799dd12e9f863e351e7795e458ee96376f04
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-util-crypto/-/dsh-util-crypto-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-util-crypto) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Zero-dependency browser-safe UUID and byte-encoding helpers

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-crypto/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-crypto/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-util-crypto

%changelog
%autochangelog
