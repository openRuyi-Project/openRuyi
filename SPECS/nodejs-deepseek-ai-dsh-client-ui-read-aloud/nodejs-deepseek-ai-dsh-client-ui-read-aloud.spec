# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-read-aloud
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Read assistant replies aloud from the message action row
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:8416af316309854dc0f1f87a57a0ac56b9a10d3fae81de598fb328f260b07bba
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-read-aloud/-/dsh-client-ui-read-aloud-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-read-aloud) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Read assistant replies aloud from the message action row

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-read-aloud/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-read-aloud/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-read-aloud

%changelog
%autochangelog
