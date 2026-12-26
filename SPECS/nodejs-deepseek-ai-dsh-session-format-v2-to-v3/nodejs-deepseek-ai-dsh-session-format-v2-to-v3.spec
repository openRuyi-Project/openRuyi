# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-session-format-v2-to-v3
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Streaming system-prompt, canonical-envelope and PTC migration into V3
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:a17eb812b7d271e641223cf303912592ee7c5ebb986992d397e9e7b53fc685e3
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-session-format-v2-to-v3/-/dsh-session-format-v2-to-v3-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-session-format-v2-to-v3) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-session-format) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-format-v0-to-v1) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-format-v1-to-v2) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-session-format) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-format-v0-to-v1) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-format-v1-to-v2) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Streaming system-prompt, canonical-envelope and PTC migration into V3

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format-v2-to-v3/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format-v2-to-v3/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format-v2-to-v3

%changelog
%autochangelog
