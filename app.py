import streamlit as st
import pandas as pd

from data import courses_data, colleges_data
from database import add_favorite, remove_favorite, get_favorites, is_favorite
from styles import get_css

st.set_page_config(page_title="Culinary Course Selector", page_icon="🍳", layout="wide")

if 'comparing_courses' not in st.session_state:
    st.session_state.comparing_courses = []
if 'show_college_detail' not in st.session_state:
    st.session_state.show_college_detail = None
if 'favorites' not in st.session_state:
    st.session_state.favorites = []

query_params = st.query_params
if 'course' in query_params:
    st.session_state.selected_course = query_params['course']
elif 'selected_course' not in st.session_state:
    st.session_state.selected_course = None

st.markdown(get_css(), unsafe_allow_html=True)

st.title("🍳 Culinary Course Explorer")
st.markdown("### Discover Your Perfect Culinary Path")
st.markdown("---")

page = st.sidebar.radio("Navigation", ["🏠 Browse Courses", "🎓 View Colleges", "📊 Compare Courses", "❤️ My Favorites"])

if page == "🏠 Browse Courses":
    st.header("Choose Your Culinary Specialty")
    st.write("Select a course to explore colleges offering this program")
    
    cols = st.columns(2)
    
    for idx, (course_name, course_info) in enumerate(courses_data.items()):
        with cols[idx % 2]:
            st.markdown(f"""
                <div class="course-card">
                    <h3>{course_info['icon']} {course_name}</h3>
                    <p>{course_info['description']}</p>
                </div>
            """, unsafe_allow_html=True)
            
            col_a, col_b, col_c = st.columns([2, 1, 1])
            
            with col_a:
                if st.button(f"View Colleges", key=f"btn_{course_name}"):
                    st.session_state.selected_course = course_name
                    st.query_params['course'] = course_name
                    st.success(f"✅ Selected: {course_name}")
                    st.info("Navigate to 'View Colleges' page!")
            
            with col_b:
                if is_favorite('course', course_name):
                    if st.button("💔 Unfavorite", key=f"unfav_{course_name}"):
                        remove_favorite('course', course_name)
                        st.rerun()
                else:
                    if st.button("❤️ Favorite", key=f"fav_{course_name}"):
                        add_favorite('course', course_name)
                        st.rerun()
            
            with col_c:
                if course_name in st.session_state.comparing_courses:
                    if st.button("➖ Remove", key=f"cmp_rem_{course_name}"):
                        st.session_state.comparing_courses.remove(course_name)
                        st.rerun()
                else:
                    if st.button("➕ Compare", key=f"cmp_add_{course_name}"):
                        if len(st.session_state.comparing_courses) < 3:
                            st.session_state.comparing_courses.append(course_name)
                            st.rerun()
                        else:
                            st.warning("You can compare up to 3 courses at a time")

elif page == "🎓 View Colleges":
    st.header("🎓 Culinary Colleges & Institutes")
    
    if st.session_state.selected_course:
        st.info(f"📚 Showing colleges for: **{st.session_state.selected_course}**")
    else:
        st.warning("⚠️ Please select a course from the 'Browse Courses' page first!")
    
    st.markdown("### Filter Options")
    
    if 'filter_budget_min' not in st.session_state:
        st.session_state.filter_budget_min = int(query_params.get('budget_min', 5000))
    if 'filter_budget_max' not in st.session_state:
        st.session_state.filter_budget_max = int(query_params.get('budget_max', 50000))
    if 'filter_min_rating' not in st.session_state:
        st.session_state.filter_min_rating = float(query_params.get('min_rating', 0.0))
    if 'filter_search' not in st.session_state:
        st.session_state.filter_search = query_params.get('search', '')
    if 'filter_countries' not in st.session_state:
        if 'countries' in query_params:
            country_str = query_params.get('countries', '')
            st.session_state.filter_countries = country_str.split(',') if country_str else []
        else:
            st.session_state.filter_countries = []
    if 'filter_durations' not in st.session_state:
        if 'durations' in query_params:
            duration_str = query_params.get('durations', '')
            st.session_state.filter_durations = duration_str.split(',') if duration_str else []
        else:
            st.session_state.filter_durations = []
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        budget_range = st.slider(
            "Annual Tuition Budget (USD)",
            min_value=5000,
            max_value=50000,
            value=(st.session_state.filter_budget_min, st.session_state.filter_budget_max),
            step=1000,
            format="$%d",
            key="budget_slider"
        )
        if budget_range != (st.session_state.filter_budget_min, st.session_state.filter_budget_max):
            st.session_state.filter_budget_min = budget_range[0]
            st.session_state.filter_budget_max = budget_range[1]
            st.query_params['budget_min'] = str(budget_range[0])
            st.query_params['budget_max'] = str(budget_range[1])
    
    with col2:
        all_countries = set()
        for colleges in colleges_data.values():
            for college in colleges:
                all_countries.add(college.get('country', 'Unknown'))
        country_filter = st.multiselect("Filter by Country", sorted(all_countries), default=st.session_state.filter_countries, key="country_select")
        if country_filter != st.session_state.filter_countries:
            st.session_state.filter_countries = country_filter
            if country_filter:
                st.query_params['countries'] = ','.join(country_filter)
            elif 'countries' in st.query_params:
                del st.query_params['countries']
    
    with col3:
        min_rating = st.slider("Minimum Rating", min_value=0.0, max_value=5.0, value=st.session_state.filter_min_rating, step=0.1, key="rating_slider")
        if min_rating != st.session_state.filter_min_rating:
            st.session_state.filter_min_rating = min_rating
            st.query_params['min_rating'] = str(min_rating)
    
    col4, col5 = st.columns(2)
    
    with col4:
        all_durations = set()
        for colleges in colleges_data.values():
            for college in colleges:
                all_durations.add(college['duration'])
        duration_filter = st.multiselect("Filter by Duration", sorted(all_durations), default=st.session_state.filter_durations, key="duration_select")
        if duration_filter != st.session_state.filter_durations:
            st.session_state.filter_durations = duration_filter
            if duration_filter:
                st.query_params['durations'] = ','.join(duration_filter)
            elif 'durations' in st.query_params:
                del st.query_params['durations']
    
    with col5:
        search_query = st.text_input("🔍 Search Colleges", value=st.session_state.filter_search, key="search_input")
        if search_query != st.session_state.filter_search:
            st.session_state.filter_search = search_query
            st.query_params['search'] = search_query
    
    st.markdown("---")
    
    if st.session_state.show_college_detail:
        college = st.session_state.show_college_detail
        st.markdown("### 📋 College Profile")
        
        st.markdown(f"""
            <div class="college-detail-box">
                <h2>🏛️ {college['name']}</h2>
                <hr style="border: 1px solid #FF6B35; margin: 15px 0;">
            </div>
        """, unsafe_allow_html=True)
        
        detail_col1, detail_col2 = st.columns(2)
        
        with detail_col1:
            st.markdown("#### 📍 Location & Contact")
            st.write(f"**Location:** {college['location']}")
            st.write(f"**Country:** {college['country']}")
            st.write(f"**Website:** [{college['contact']}]({college['contact']})")
            st.write(f"**Email:** {college['email']}")
            
            st.markdown("#### 💰 Financial Information")
            st.metric("Annual Tuition", f"${college['tuition']:,}")
            st.write(f"**Program Duration:** {college['duration']}")
        
        with detail_col2:
            st.markdown("#### 🎓 Accreditation & Quality")
            st.write(f"**Accreditation:** {college['accreditation']}")
            st.metric("Rating", f"{college['rating']}/5.0")
            st.write("⭐" * int(college['rating']))
            
            st.markdown("#### 🏢 Facilities")
            st.write(college['facilities'])
        
        st.markdown("---")
        st.markdown("### 📧 Contact This College")
        
        with st.expander("✉️ Send Inquiry Email"):
            st.write(f"Ready to reach out to {college['name']}?")
            st.write(f"Click below to send an email inquiry:")
            st.markdown(f"[📨 Email {college['name']}](mailto:{college['email']}?subject=Inquiry%20about%20Programs&body=Hello%2C%0A%0AI%20am%20interested%20in%20learning%20more%20about%20your%20programs.%0A%0AThank%20you!)", unsafe_allow_html=True)
            st.write(f"Or visit their website: [{college['contact']}]({college['contact']})")
        
        col_back, col_fav = st.columns([3, 1])
        with col_back:
            if st.button("⬅️ Back to College List", use_container_width=True):
                st.session_state.show_college_detail = None
                st.rerun()
        
        with col_fav:
            if is_favorite('college', college['name']):
                if st.button("💔 Unfavorite", use_container_width=True):
                    remove_favorite('college', college['name'])
                    st.rerun()
            else:
                if st.button("❤️ Favorite", use_container_width=True):
                    add_favorite('college', college['name'])
                    st.rerun()
    
    elif st.session_state.selected_course:
        colleges = colleges_data.get(st.session_state.selected_course, [])
        
        filtered_colleges = [
            college for college in colleges
            if budget_range[0] <= college["tuition"] <= budget_range[1]
            and (not country_filter or college.get('country', 'Unknown') in country_filter)
            and college['rating'] >= min_rating
            and (not duration_filter or college['duration'] in duration_filter)
            and (search_query.lower() in college["name"].lower() or 
                 search_query.lower() in college["location"].lower() or
                 search_query == "")
        ]
        
        st.subheader(f"Found {len(filtered_colleges)} college(s)")
        
        if filtered_colleges:
            for college in filtered_colleges:
                col1, col2, col3, col4 = st.columns([3, 2, 1, 1])
                
                with col1:
                    st.markdown(f"### 🏛️ {college['name']}")
                    st.write(f"📍 {college['location']}")
                
                with col2:
                    st.metric("Annual Tuition", f"${college['tuition']:,}")
                    st.write(f"⏱️ Duration: {college['duration']}")
                
                with col3:
                    st.metric("Rating", f"{college['rating']}/5.0")
                    st.write("⭐" * int(college['rating']))
                
                with col4:
                    if st.button("ℹ️ Details", key=f"detail_{college['name']}"):
                        st.session_state.show_college_detail = college
                        st.rerun()
                    
                    if is_favorite('college', college['name']):
                        if st.button("💔", key=f"unfav_col_{college['name']}"):
                            remove_favorite('college', college['name'])
                            st.rerun()
                    else:
                        if st.button("❤️", key=f"fav_col_{college['name']}"):
                            add_favorite('college', college['name'])
                            st.rerun()
                
                st.markdown("---")
        else:
            st.warning("😔 No colleges found matching your criteria. Try adjusting your filters.")
    else:
        st.info("👈 Please select a course from the 'Browse Courses' page to view colleges!")

elif page == "📊 Compare Courses":
    st.header("📊 Course Comparison")
    
    if len(st.session_state.comparing_courses) < 2:
        st.info("Please add at least 2 courses to compare from the 'Browse Courses' page")
        st.write(f"Currently selected: {len(st.session_state.comparing_courses)} course(s)")
        if st.session_state.comparing_courses:
            for course in st.session_state.comparing_courses:
                st.write(f"- {courses_data[course]['icon']} {course}")
    else:
        st.success(f"Comparing {len(st.session_state.comparing_courses)} courses")
        
        st.markdown("### Overview Comparison")
        cols = st.columns(len(st.session_state.comparing_courses))
        
        for idx, course_name in enumerate(st.session_state.comparing_courses):
            with cols[idx]:
                course_info = courses_data[course_name]
                st.markdown(f"""
                    <div class="comparison-card">
                        <h3 style="text-align: center;">{course_info['icon']}</h3>
                        <h4 style="text-align: center;">{course_name}</h4>
                    </div>
                """, unsafe_allow_html=True)
                st.write(course_info['description'])
                
                colleges = colleges_data.get(course_name, [])
                avg_tuition = sum(c['tuition'] for c in colleges) / len(colleges) if colleges else 0
                avg_rating = sum(c['rating'] for c in colleges) / len(colleges) if colleges else 0
                min_tuition = min(c['tuition'] for c in colleges) if colleges else 0
                max_tuition = max(c['tuition'] for c in colleges) if colleges else 0
                
                st.metric("# of Colleges", len(colleges))
                st.metric("Avg. Tuition", f"${avg_tuition:,.0f}")
                st.metric("Tuition Range", f"${min_tuition:,} - ${max_tuition:,}")
                st.metric("Avg. Rating", f"{avg_rating:.1f}/5.0")
                
                if st.button(f"Remove", key=f"remove_cmp_{course_name}", use_container_width=True):
                    st.session_state.comparing_courses.remove(course_name)
                    st.rerun()
        
        st.markdown("---")
        st.markdown("### Detailed Comparison Table")
        
        comparison_data = []
        for course_name in st.session_state.comparing_courses:
            colleges = colleges_data.get(course_name, [])
            avg_tuition = sum(c['tuition'] for c in colleges) / len(colleges) if colleges else 0
            min_tuition = min(c['tuition'] for c in colleges) if colleges else 0
            max_tuition = max(c['tuition'] for c in colleges) if colleges else 0
            avg_rating = sum(c['rating'] for c in colleges) / len(colleges) if colleges else 0
            max_rating = max(c['rating'] for c in colleges) if colleges else 0
            
            duration_types = set(c['duration'] for c in colleges)
            countries = set(c['country'] for c in colleges)
            
            comparison_data.append({
                'Course': course_name,
                'Total Colleges': len(colleges),
                'Avg Tuition': f"${avg_tuition:,.0f}",
                'Min Tuition': f"${min_tuition:,.0f}",
                'Max Tuition': f"${max_tuition:,.0f}",
                'Avg Rating': f"{avg_rating:.2f}",
                'Max Rating': f"{max_rating:.1f}",
                'Duration Options': len(duration_types),
                'Countries Available': len(countries)
            })
        
        df = pd.DataFrame(comparison_data)
        st.dataframe(df, use_container_width=True, hide_index=True)
        
        st.markdown("---")
        st.markdown("### Top Colleges by Course")
        
        comp_cols = st.columns(len(st.session_state.comparing_courses))
        
        for idx, course_name in enumerate(st.session_state.comparing_courses):
            with comp_cols[idx]:
                st.markdown(f"#### {courses_data[course_name]['icon']} {course_name}")
                colleges = colleges_data.get(course_name, [])
                top_colleges = sorted(colleges, key=lambda x: x['rating'], reverse=True)[:3]
                
                for i, college in enumerate(top_colleges, 1):
                    st.write(f"{i}. **{college['name']}** ({college['rating']}/5.0)")
                    st.write(f"   ${college['tuition']:,} - {college['duration']}")

elif page == "❤️ My Favorites":
    st.header("❤️ My Favorites")
    
    all_favorites = get_favorites()
    
    if not all_favorites:
        st.info("You haven't added any favorites yet. Go to 'Browse Courses' or 'View Colleges' to add some!")
    else:
        favorite_courses = [fav[1] for fav in all_favorites if fav[0] == 'course']
        favorite_colleges = [fav[1] for fav in all_favorites if fav[0] == 'college']
        
        if favorite_courses:
            st.subheader(f"📚 Favorite Courses ({len(favorite_courses)})")
            cols = st.columns(2)
            for idx, course_name in enumerate(favorite_courses):
                with cols[idx % 2]:
                    course_info = courses_data.get(course_name)
                    if course_info:
                        st.markdown(f"""
                            <div class="course-card">
                                <h3>{course_info['icon']} {course_name}</h3>
                                <p>{course_info['description']}</p>
                            </div>
                        """, unsafe_allow_html=True)
                        
                        col_a, col_b = st.columns(2)
                        with col_a:
                            if st.button(f"View Colleges", key=f"fav_view_{course_name}", use_container_width=True):
                                st.session_state.selected_course = course_name
                                st.query_params['course'] = course_name
                                st.info("Navigate to 'View Colleges' page!")
                        with col_b:
                            if st.button("💔 Remove", key=f"fav_remove_{course_name}", use_container_width=True):
                                remove_favorite('course', course_name)
                                st.rerun()
            st.markdown("---")
        
        if favorite_colleges:
            st.subheader(f"🏛️ Favorite Colleges ({len(favorite_colleges)})")
            for college_name in favorite_colleges:
                found_college = None
                for colleges in colleges_data.values():
                    for college in colleges:
                        if college['name'] == college_name:
                            found_college = college
                            break
                    if found_college:
                        break
                
                if found_college:
                    col1, col2, col3, col4 = st.columns([3, 2, 1, 1])
                    
                    with col1:
                        st.markdown(f"### 🏛️ {found_college['name']}")
                        st.write(f"📍 {found_college['location']}")
                    
                    with col2:
                        st.metric("Annual Tuition", f"${found_college['tuition']:,}")
                        st.write(f"⏱️ Duration: {found_college['duration']}")
                    
                    with col3:
                        st.metric("Rating", f"{found_college['rating']}/5.0")
                    
                    with col4:
                        if st.button("ℹ️ View", key=f"fav_detail_{college_name}"):
                            st.session_state.show_college_detail = found_college
                            st.rerun()
                        if st.button("💔", key=f"fav_col_remove_{college_name}"):
                            remove_favorite('college', college_name)
                            st.rerun()
                    
                    st.markdown("---")

st.markdown("---")
st.markdown("*Explore your culinary passion and find the perfect institution for your journey!* 🍴")
