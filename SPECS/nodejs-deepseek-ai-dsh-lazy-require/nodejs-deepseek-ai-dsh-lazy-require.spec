# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-lazy-require
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Caller-relative, success-cached lazy loading for CommonJS-compatible Host dependencies
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:70a5f31e7d1c88536cb5558ffe831e2f1154ae09d6f6a6cb3ba4cfa21917e15d
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-lazy-require/-/dsh-lazy-require-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-lazy-require) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Caller-relative, success-cached lazy loading for CommonJS-compatible Host dependencies

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-lazy-require/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-lazy-require/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-lazy-require

%changelog
%autochangelog
