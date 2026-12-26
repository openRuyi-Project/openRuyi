# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-session-format-catalog
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Build-static first-party Session format codec and migration catalog
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:359fdca51bbd10d35c59585e427df051c1c5a38437d9253fd01d970afac1eadc
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-session-format-catalog/-/dsh-session-format-catalog-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-session-format-catalog) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-format) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-format-v0-to-v1) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-format-v1-to-v2) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-format-v2-to-v3) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-format-v3-to-v4) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-compaction-image-offload) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-store) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-format) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-format-v0-to-v1) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-format-v1-to-v2) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-format-v2-to-v3) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-format-v3-to-v4) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-compaction-image-offload) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-store) = 0.3.0-rc.5

%description
Build-static first-party Session format codec and migration catalog

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format-catalog/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format-catalog/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format-catalog

%changelog
%autochangelog
